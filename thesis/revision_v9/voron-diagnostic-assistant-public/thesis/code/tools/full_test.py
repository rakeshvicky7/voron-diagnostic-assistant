"""Full combined test: logs + all databases + language model + questions, together and one by one (101 held-out cases).

Conditions (the symptom graph always makes the final ranking):
  A  graph only                         first message, word reading (thesis version)
  B  + all databases                    shared-supplier rule over ALL links of the unified database (hand-made, config,
                                        manual pictures; weight 0.1 frozen on development cases) + case memory of the
                                        development cases (earlier solved cases; the tested case is never in it)
  C  + language model                   Qwen reads the message by meaning (symptoms + parts already replaced, quotes checked)
                                        and arm G (Qwen with cards and failure graph) gives its top 3 as a boost (5/3/2)
  D  + log                              simulated Klipper log of the faulty printer (src/twin/sim_log.py; optimistic)
  E  + ideal answers                    up to 3 questions answered from the true part (perfect technician; upper bound)
  ALL = B + C + D + E                   everything together
  ALL-realistic = B + C + D + realistic answers (technician who knows only the forum-thread facts; real cases only)
Also each source removed from ALL in turn, to see what each one adds on top of the others.

The language model is needed for C (and ALL). Its answers are cached (eval/full_test_cache.json, eval/orchestrator_cache.json),
so a second run is instant. Without a model, C falls back to no language model and the report says so.
Run in the agent folder, Ollama running (or PROVIDER=openai with a Groq key, much faster):
    py -3.12 tools\\full_test.py
Writes eval/full_test.md and eval/full_test_cases.csv
"""
import os, sys, json, csv, pathlib, time
os.environ["FMEA_NO_LEARN"] = "1"; os.environ.setdefault("F_UP", "0.1"); os.environ["F_UP_DB"] = "1"
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import engine as E, evaluate as EV, orchestrator as O
from fmea.cases import Memory, load as load_cases
from twin.sim_log import write_log, read_log

HELD = ("test_B", "test_C", "test_D", "test_E", "test_F", "test_G", "test_H")
NQ = 3
CACHE = A / "eval" / "full_test_cache.json"
FACTS = json.loads((A / "eval/thread_facts/all_facts.json").read_text(encoding="utf-8")) if (A / "eval/thread_facts/all_facts.json").exists() else {}
SAVED_G = EV.g_preds()
MEM = Memory(load_cases(["dev"]))           # earlier solved cases (development split only)


def cache():
    try: return json.loads(CACHE.read_text(encoding="utf-8"))
    except Exception: return {}


def g_top3(cid, text):
    """Arm G answer: from the saved evaluation run, from this test's cache, or run live (needs the model)."""
    if cid in SAVED_G: return SAVED_G[cid], "saved"
    c = cache()
    if cid in c: return c[cid], "cache"
    try:
        os.environ.pop("STUB", None)
        from assistant_v2 import engine as E2
        E2.USE_AGENT_PRIOR = True; t = time.time(); top = E2.agent_top3(text)
        if top:
            c = cache(); c[cid] = top; CACHE.write_text(json.dumps(c, indent=1), encoding="utf-8")
            print(f"   arm G live for {cid}: {top} ({time.time() - t:.0f} s)")
        return top, ("live" if top else "none")
    except Exception as e:
        print("   arm G not available:", e); return [], "none"


def ideal(sid, part):
    p = max((E.p_sym(m, sid) for m in E.MODES if E.MODES[m]["part"] == part), default=0)
    return True if p >= 0.5 else False if p <= 0.12 else None


TECH = ("You are the person at a 3D printer that has a problem. You know ONLY these facts about your printer and what happened. "
        "Answer the question with yes, no or unknown, using only the facts. If the facts do not clearly say, answer unknown. "
        "Return JSON {\"answer\": \"yes\" | \"no\" | \"unknown\"}.")
T_SCHEMA = {"type": "object", "required": ["answer"], "properties": {"answer": {"type": "string", "enum": ["yes", "no", "unknown"]}}}
def realistic(sid, facts):
    r = O.ask(TECH, json.dumps({"facts": facts, "question": E.S[sid][0]}, ensure_ascii=False), T_SCHEMA, 20, 4096)
    return {"yes": True, "no": False}.get(r.get("answer"))


def diagnose(cid, text, prim, use_db, llm, log, answers):
    ses = O.new_session(); ses.describe(text)
    if use_db: ses.mem_boost = MEM.boost(text, skip_id=cid)
    if llm["on"]:
        for s, c in llm["obs"].items():
            if s not in ses.ev: ses.ev[s] = c
        O.apply_rule_out(ses, llm["ruled_out"]); O.drop_ruled_out_mentions(ses, text)
        if llm["g"]: ses.boost = E.boost_from_ranking(llm["g"])
    if log:
        for s, c in log.items():
            if s not in ses.ev: ses.ev[s] = c
    if answers:
        for _ in range(NQ):
            pm, _ = ses.state(); q = E.next_question(ses.ev, pm, ses.asked)
            if not q: break
            sid = q[0][2]; ses.answer(sid, answers(sid))
    w = E.UP_W
    if not use_db: E.UP_W = 0.0                       # the shared-supplier rule belongs to "all databases"
    try: parts = list(ses.state()[1])[:3]
    finally: E.UP_W = w
    return parts


def rank(parts, ok): return next((i + 1 for i, p in enumerate(parts) if p in ok), None)


S = EV.load(); rows = []; model_ok = 0
for name in HELD:
    for cid, text, ok, prim in S[name]:
        u = O.understand(text, True, False); g, gsrc = g_top3(cid, text)
        llm = {"on": True, "obs": u["observations"], "ruled_out": u["ruled_out"], "g": g}
        model_ok += u["by"] == "model" and bool(g)
        off = {"on": False}
        log = read_log(write_log(prim, cid)); idl = lambda s: ideal(s, prim)
        C = {
            "A graph only": (False, off, None, None),
            "B + all databases": (True, off, None, None),
            "C + language model": (False, llm, None, None),
            "D + log": (False, off, log, None),
            "E + ideal answers": (False, off, None, idl),
            "ALL": (True, llm, log, idl),
            "ALL without databases": (False, llm, log, idl),
            "ALL without language model": (True, off, log, idl),
            "ALL without log": (True, llm, None, idl),
            "ALL without answers": (True, llm, log, None),
        }
        r = {"id": cid, "set": name, "part": prim, "g_source": gsrc, "reader": u["by"]}
        for k, (db, l, lg, an) in C.items(): r[k] = rank(diagnose(cid, text, prim, db, l, lg, an), ok)
        if cid in FACTS and FACTS[cid].get("fetched"):
            f = FACTS[cid]["facts"]; r["ALL-realistic"] = rank(diagnose(cid, text, prim, True, llm, log, lambda s: realistic(s, f)), ok)
        rows.append(r); print(cid, {k: r[k] for k in C})

KEYS = ["A graph only", "B + all databases", "C + language model", "D + log", "E + ideal answers", "ALL",
        "ALL-realistic", "ALL without databases", "ALL without language model", "ALL without log", "ALL without answers"]
n = len(rows)
L = ["# Full combined test: logs + all databases + language model + questions", "",
     f"101 held-out cases. The language model answered for {model_ok}/{n} cases (understanding and arm G); "
     "the log is simulated (optimistic); ideal answers are an upper bound; 'ALL-realistic' uses a technician who knows only the forum-thread facts (real cases only).", "",
     "| Condition | Right first | Within 2 checks | Top 3 |", "|---|---|---|---|"]
for k in KEYS:
    v = [r[k] for r in rows if k in r]; m = len(v)
    if not m: continue
    t1 = sum(x == 1 for x in v); t2 = sum(bool(x and x <= 2) for x in v); t3 = sum(bool(x and x <= 3) for x in v)
    L.append(f"| {k}{'' if m == n else f' (n={m})'} | {t1}/{m} ({100*t1/m:.0f} %) | {t2}/{m} ({100*t2/m:.0f} %) | {t3}/{m} ({100*t3/m:.0f} %) |")
(A / "eval/full_test.md").write_text("\n".join(L) + "\n", encoding="utf-8")
with open(A / "eval/full_test_cases.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, ["id", "set", "part", "g_source", "reader"] + KEYS, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
print("\n".join(L))
