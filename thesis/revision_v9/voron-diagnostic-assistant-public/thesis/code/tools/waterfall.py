"""Where does the missing accuracy go? A waterfall over the held-out cases (the professor's analysis).

For every held-out case (test_B .. test_H, 101 cases) the symptom graph is run with more and more information:
  1  one-shot         the first message only (what the thesis reports)
  2  + log            plus a simulated Klipper log of the faulty printer (src/twin/sim_log.py)
  3  + realistic Q&A  plus up to 3 follow-up questions answered by a simulated technician who knows ONLY the observable
                      facts of the real forum thread (eval/thread_facts/all_facts.json, cause and fix left out);
                      "unknown" when the thread does not say. Needs a language model (Ollama or PROVIDER=openai).
                      Real cases only (87); constructed cases have no thread.
  4  + log + realistic Q&A
  5  + ideal Q&A      up to 3 questions answered from the true part's failure modes (perfect technician): an upper bound,
                      partly circular because the answers come from the same graph
  6  + log + ideal Q&A
Reported: right part first, within 2 checks, top 3; overall, per set, and per kind of fault
(sensor-visible: electrical, thermal, firmware, host  vs  not sensor-visible: mechanical, material, slicer).

Run in the agent folder:   py -3.12 tools\\waterfall.py            (steps 1, 2, 5, 6; no model needed, seconds)
                           py -3.12 tools\\waterfall.py --tech      (also 3 and 4; uses the language model, cached)
Writes eval/waterfall.md, eval/waterfall_cases.csv, eval/fig_waterfall.png
"""
import os, sys, json, csv, pathlib, collections, re
os.environ.setdefault("STUB", "1"); os.environ["FMEA_NO_LEARN"] = "1"
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import engine as E, evaluate as EV, orchestrator as O
from twin.sim_log import write_log, read_log

HELD = ("test_B", "test_C", "test_D", "test_E", "test_F", "test_G", "test_H")
NQ = 3
VISIBLE = {"hotend_heater", "hotend_thermistor", "bed_heater", "bed_thermistor", "controller_board", "host_computer", "power_supply",
           "mains_power_input", "dc_power_wiring", "umbilical_wiring", "firmware_config_macros", "filament_runout_sensor",
           "z_endstop", "xy_motors_drivers", "bed_thermal_fuse"}
FACTS = json.loads((A / "eval/thread_facts/all_facts.json").read_text(encoding="utf-8")) if (A / "eval/thread_facts/all_facts.json").exists() else {}
USE_TECH = "--tech" in sys.argv


def ideal_answer(sid, part):
    """Perfect technician: the true part's most fitting failure mode decides (yes >= 0.5, no if not a symptom of it)."""
    p = max((E.p_sym(m, sid) for m in E.MODES if E.MODES[m]["part"] == part), default=0)
    return True if p >= 0.5 else False if p <= 0.12 else None


TECH = ("You are the person at a 3D printer that has a problem. You know ONLY these facts about your printer and what happened. "
        "Answer the question with yes, no or unknown, using only the facts. If the facts do not clearly say, answer unknown. "
        "Return JSON {\"answer\": \"yes\" | \"no\" | \"unknown\"}.")
T_SCHEMA = {"type": "object", "required": ["answer"], "properties": {"answer": {"type": "string", "enum": ["yes", "no", "unknown"]}}}


def tech_answer(sid, facts):
    r = O.ask(TECH, json.dumps({"facts": facts, "question": E.S[sid][0]}, ensure_ascii=False), T_SCHEMA, 20, 4096)
    return {"yes": True, "no": False}.get(r.get("answer"))


def run(text, ev_extra=None, answerer=None):
    ses = E.Session(text)
    for s, c in (ev_extra or {}).items():
        if s not in ses.ev: ses.ev[s] = c
    asked = []
    for _ in range(NQ if answerer else 0):
        pm, pp = ses.state()
        q = E.next_question(ses.ev, pm, ses.asked)
        if not q: break
        sid = q[0][2]; a = answerer(sid); ses.answer(sid, a); asked.append((sid, a))
    return list(ses.state()[1])[:3], asked


def rank(parts, ok): return next((i + 1 for i, p in enumerate(parts) if p in ok), None)


S = EV.load(); rows = []
for name in HELD:
    for cid, text, ok, prim in S[name]:
        logev = read_log(write_log(prim, cid))
        r = {"id": cid, "set": name, "part": prim, "visible": prim in VISIBLE, "real": cid in FACTS and FACTS[cid].get("fetched")}
        steps = {"1 one-shot": run(text)[0], "2 + log": run(text, logev)[0],
                 "5 + ideal Q&A": run(text, None, lambda s: ideal_answer(s, prim))[0],
                 "6 + log + ideal Q&A": run(text, logev, lambda s: ideal_answer(s, prim))[0]}
        if USE_TECH and r["real"]:
            f = FACTS[cid]["facts"]
            steps["3 + realistic Q&A"], qa = run(text, None, lambda s: tech_answer(s, f))
            steps["4 + log + realistic Q&A"] = run(text, logev, lambda s: tech_answer(s, f))[0]
            r["tech_answers"] = "; ".join(f"{s}={'yes' if a else 'no' if a is False else '?'}" for s, a in qa)
        for k, parts in steps.items(): r[k] = rank(parts, ok)
        r["log_symptoms"] = " ".join(s for s, c in logev.items() if c > 0)
        rows.append(r); print(cid, {k: r[k] for k in steps})

STEPS = ["1 one-shot", "2 + log", "3 + realistic Q&A", "4 + log + realistic Q&A", "5 + ideal Q&A", "6 + log + ideal Q&A"]
def table(sub, title):
    n = len(sub); L = [f"### {title} ({n} cases)", "", "| Step | Right first | Within 2 checks | Top 3 |", "|---|---|---|---|"]
    out = {}
    for st in STEPS:
        vals = [x.get(st) for x in sub if st in x]
        if not vals: continue
        m = len(vals); t1 = sum(v == 1 for v in vals); t2 = sum(bool(v and v <= 2) for v in vals); t3 = sum(bool(v and v <= 3) for v in vals)
        L.append(f"| {st}{'' if m == n else f' (n={m})'} | {t1}/{m} ({100*t1/m:.0f} %) | {t2}/{m} ({100*t2/m:.0f} %) | {t3}/{m} ({100*t3/m:.0f} %) |")
        out[st] = (100 * t1 / m, 100 * t3 / m)
    return L + [""], out

L = ["# Waterfall: how much each kind of information adds", "",
     "Symptom graph (thesis version), held-out cases. Step 2 uses simulated logs (optimistic: the virtual printer shares the graph's knowledge).",
     "Steps 3-4 use a simulated technician who knows only the observable facts of the real forum thread. Steps 5-6 are an upper bound (perfect answers).", ""]
blocks = [("All held-out cases", rows), ("Real cases with thread facts", [r for r in rows if r["real"]]),
          ("Faults a machine log can see (electrical, thermal, firmware, host)", [r for r in rows if r["visible"]]),
          ("Faults a log cannot see (mechanical, material, slicer)", [r for r in rows if not r["visible"]])]
res = {}
for t, sub in blocks:
    tl, o = table(sub, t); L += tl; res[t] = o
L += ["### Per test set (right first, one-shot -> + log -> + ideal Q&A)", "", "| Set | n | One-shot | + log | + ideal Q&A | + log + ideal |", "|---|---|---|---|---|---|"]
for name in HELD:
    sub = [r for r in rows if r["set"] == name]; n = len(sub); f = lambda k: f"{sum(r[k] == 1 for r in sub)}"
    L.append(f"| {name} | {n} | {f('1 one-shot')} | {f('2 + log')} | {f('5 + ideal Q&A')} | {f('6 + log + ideal Q&A')} |")
(A / "eval/waterfall.md").write_text("\n".join(L) + "\n", encoding="utf-8")
keys = ["id", "set", "part", "visible", "real"] + [s for s in STEPS if any(s in r for r in rows)] + ["log_symptoms", "tech_answers"]
with open(A / "eval/waterfall_cases.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, keys, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
try:
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(9, 4.2)); groups = [b[0] for b in blocks[2:]] + [blocks[0][0]]
    sts = [s for s in STEPS if s in res[blocks[0][0]]]; w_ = 0.8 / len(sts)
    for i, st in enumerate(sts):
        ax.bar([g + i * w_ for g in range(len(groups))], [res[g].get(st, (0, 0))[0] for g in groups], w_, label=st)
    ax.set_xticks([g + 0.4 - w_ / 2 for g in range(len(groups))]); ax.set_xticklabels(["log-visible faults", "log-invisible faults", "all held-out"])
    ax.set_ylabel("right part first (%)"); ax.set_ylim(0, 100); ax.axhline(80, ls="--", c="grey", lw=1); ax.legend(fontsize=8, ncol=2)
    ax.set_title("Right part first, with more information"); fig.tight_layout(); fig.savefig(A / "eval/fig_waterfall.png", dpi=150)
except Exception as e: print("figure skipped:", e)
print("\n".join(L))
