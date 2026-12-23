"""Test arm R (the language model reasoning with the whole printer knowledge in context) against the symptom graph.

  graph          symptom graph alone (thesis version)
  R              the model's own reasoning: analyse -> physical mechanisms -> check and rank -> self-critique
  graph + R      the symptom graph boosted by R's top 3 parts (weights 5/3/2, like arm G)
  graph + G      for comparison, the symptom graph boosted by arm G (where an arm G answer exists)
Development first (tune prompts only here), then the held-out cases once:
    py -3.12 tools\\test_reasoner.py dev            (43 cases; 3 model calls each)
    py -3.12 tools\\test_reasoner.py held           (101 cases)
    py -3.12 tools\\test_reasoner.py held --no-pack (contamination check: the model's own knowledge, answer vocabulary only)
Each model call reads about 14,000 tokens; on a 4 GB GPU expect 1-3 minutes per call. Answers are cached: if it stops,
run the same command again. Writes eval/reasoner_<set>.md and eval/reasoner_<set>.csv
"""
import os, sys, json, csv, time, pathlib, collections
os.environ.setdefault("STUB", "1"); os.environ["FMEA_NO_LEARN"] = "1"
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
if "--no-pack" in sys.argv: os.environ["R_PACK"] = "none"      # contamination check: answer vocabulary only, no knowledge pack
TAG = ("_nopack" if "--no-pack" in sys.argv else "") + os.environ.get("R_TAG", "")   # R_TAG names a variant run (e.g. _facts_graph)
from fmea import engine as E, evaluate as EV, reasoner as R, orchestrator as O

SETS = {"dev": ("practice", "test_A"), "held": ("test_B", "test_C", "test_D", "test_E", "test_F", "test_G", "test_H")}
name = next((a for a in sys.argv[1:] if a in SETS), "dev")
S = EV.load(); G = EV.g_preds()
try: G.update(json.loads((A / "eval/full_test_cache.json").read_text(encoding="utf-8")))
except Exception: pass
if not (A / "data/knowledge_pack.txt").exists():
    import subprocess; subprocess.run([sys.executable, str(A / "tools/build_knowledge_pack.py")])

def rank(parts, ok): return next((i + 1 for i, p in enumerate(parts) if p in ok), None)


# ---- extra context (study of what surrounding information does to the model): R_CONTEXT = log | memory:K | log+memory:K
CTXMODE = os.environ.get("R_CONTEXT", "")
ALL = [(c, t, p) for s_ in S.values() for c, t, ok_, p in s_]
def _tok(x): return [w for w in __import__("re").findall(r"[a-z0-9]+", x.lower()) if len(w) > 2]
_DF = collections.Counter(w for _, t, _ in ALL for w in set(_tok(t)))
def _vec(x):
    import math; c = collections.Counter(_tok(x)); return {w: n * math.log(1 + len(ALL) / _DF.get(w, 1)) for w, n in c.items()}
def _cos(a, b):
    import math; n = sum(a[w] * b.get(w, 0) for w in a); d = math.sqrt(sum(v * v for v in a.values()) * sum(v * v for v in b.values()))
    return n / d if d else 0.0
def context(cid, text, prim):
    """The technician's message plus optional machine log and/or similar solved cases (never the tested case itself)."""
    msg = text
    if "log" in CTXMODE:
        from twin.sim_log import write_log
        msg += "\n\nKlipper log of this printer (klippy.log excerpt):\n" + write_log(prim, cid)
    if "memory" in CTXMODE:
        k = int(CTXMODE.split("memory:")[1].split("+")[0]); v = _vec(text)
        sims = sorted(((_cos(v, _vec(t)), c, t, p) for c, t, p in ALL if c != cid), reverse=True)[:k]
        msg += "\n\nEarlier solved cases on Voron printers (most similar first):\n" + "\n".join(
            f"- Reported: {t} -> confirmed faulty part: {p}" for _, c, t, p in sims)
    return msg

rows = []; t0 = time.time()
for s in SETS[name]:
    for cid, text, ok, prim in S[s]:
        t = time.time(); r = R.reason(context(cid, text, prim))
        g = [p for p, _ in E.rank_text(text, 5)]
        row = {"id": cid, "set": s, "answer": prim, "graph": rank(g, ok), "R": rank(r["ranked_parts"], ok) if r["ok"] else "no answer",
               "graph+R": rank([p for p, _ in E.rank_text(text, 5, r["ranked_parts"][:3])], ok) if r["ok"] else rank(g, ok),
               "graph+G": rank([p for p, _ in E.rank_text(text, 5, G[cid])], ok) if cid in G else "",
               "R_top3": " ".join(r["ranked_parts"][:3]), "enough_info": r["steps"].get("analyse", {}).get("enough_information"),
               "revised": r.get("revised"), "secs": round(time.time() - t)}
        rows.append(row)
        with open(A / f"eval/reasoner_steps_{name}{TAG}.jsonl", "a", encoding="utf-8") as fs: fs.write(json.dumps({"id": cid, "answer": sorted(ok), "text": text, **r}, ensure_ascii=False, default=str) + "\n")
        print(cid, {k: row[k] for k in ("graph", "R", "graph+R", "graph+G", "R_top3", "secs")})

n = len(rows); answered = sum(r["R"] != "no answer" for r in rows)
L = [f"# Arm R: the model reasons with the whole printer knowledge ({name}, {n} cases)", "",
     f"Model: {O.MODEL}; variant: facts={R.FACTS}, critique={R.CRIT}, think={os.environ.get('LLM_THINK', 'default')}; " + ("NO knowledge pack (answer vocabulary only: part and failure-mode names). " if "nopack" in TAG else "knowledge pack in every call (about 14,000 tokens). ") + f"The model answered {answered}/{n} cases. "
     f"Self-critique revised the ranking in {sum(bool(r['revised']) for r in rows)} cases; it judged the message 'enough' in "
     f"{sum(r['enough_info'] is True for r in rows)} cases. Total time {round((time.time() - t0) / 60)} min.", "",
     "| Method | Right first | Within 2 checks | Top 3 |", "|---|---|---|---|"]
for k, lab in (("graph", "Symptom graph alone (thesis)"), ("R", "Arm R: model reasoning with full knowledge"), ("graph+R", "Symptom graph + R boost"), ("graph+G", "Symptom graph + arm G boost")):
    v = [r[k] for r in rows if r[k] != ""]; v = [x if isinstance(x, int) else None for x in v]; m = len(v)
    if not m: continue
    f = lambda c: f"{c}/{m} ({100 * c / m:.0f} %)"
    L.append(f"| {lab}{'' if m == n else f' (n={m})'} | {f(sum(x == 1 for x in v))} | {f(sum(bool(x and x <= 2) for x in v))} | {f(sum(bool(x and x <= 3) for x in v))} |")
(A / f"eval/reasoner_{name}{TAG}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
with open(A / f"eval/reasoner_{name}{TAG}.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, list(rows[0])); w.writeheader(); w.writerows(rows)
print("\n".join(L))
