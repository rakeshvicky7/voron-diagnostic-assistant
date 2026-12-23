"""Well-explained problems: how well do the methods answer when the technician describes the fault properly?

Input per case = the first message + all observable facts from the whole forum thread (evaluation/full_reports.json,
86 real held-out cases, about 170 words each; facts were extracted without the cause or the fix).
  graph       symptom graph alone
  oneshot     Qwen, ONE call with the knowledge pack: "give the 3 most likely failure modes"   (plain model, no loop)
  R           arm R (analyse -> check -> self-critique) with the knowledge pack
  graph+1     symptom graph boosted by the one-shot top 3 (5/3/2)
  graph+R     symptom graph boosted by arm R's top 3
The same is reported for the first message alone (same 86 cases) for comparison.
Run on Kaggle:  LLM_MODEL=qwen2.5:32b-instruct python tools/test_full_reports.py  -> eval/full_reports_<model>.md/.csv
Option --no-R skips arm R (one-shot only: about 4x faster).
"""
import os, sys, json, csv, time, pathlib
os.environ.setdefault("STUB", "1"); os.environ["FMEA_NO_LEARN"] = "1"
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import engine as E, evaluate as EV, reasoner as R, orchestrator as O

CASES = json.loads((A / "evaluation/full_reports.json").read_text(encoding="utf-8"))
S = EV.load(); OPEN = {cid: t for s in S for cid, t, ok, p in S[s]}
ONESHOT = """A technician reports a fault on a Voron 0.2. Using the knowledge above and your engineering knowledge, give the 3
most likely failure modes (ids from the knowledge), most likely first.
Report: """
S1 = {"type": "object", "required": ["ranking"], "properties": {"ranking": {"type": "array", "minItems": 1, "maxItems": 3,
      "items": {"type": "string", "enum": R.MODES}}}}

def oneshot(text):
    a = O.ask(R.system(), ONESHOT + text, S1, 200, R.CTX)
    return R.parts_from([m for m in a.get("ranking", []) if m in R.MODE_PART])

def rk(parts, ok): return next((i + 1 for i, p in enumerate(parts) if p in ok), None)
def graph(text, boost=None): return [p for p, _ in E.rank_text(text, 5, boost)] if boost else [p for p, _ in E.rank_text(text, 5)]

rows = []; t0 = time.time(); doR = "--no-R" not in sys.argv
for cid, c in CASES.items():
    ok = set(c["accepted"])
    for kind, text in (("opener", OPEN[cid]), ("full", c["report"])):
        one = oneshot(text); r = R.reason(text) if doR else {"ok": False, "ranked_parts": []}
        row = {"id": cid, "set": c["set"], "input": kind, "graph": rk(graph(text), ok), "oneshot": rk(one, ok),
               "graph+1": rk(graph(text, one[:3]), ok) if one else rk(graph(text), ok), "oneshot_top3": " ".join(one[:3])}
        if doR:
            row["R"] = rk(r["ranked_parts"], ok) if r["ok"] else None
            row["graph+R"] = rk(graph(text, r["ranked_parts"][:3]), ok) if r["ok"] else rk(graph(text), ok)
        rows.append(row); print(cid, kind, {k: v for k, v in row.items() if k not in ("id", "set", "input")}, flush=True)

meths = ["graph", "oneshot", "graph+1"] + (["R", "graph+R"] if doR else [])
lab = {"graph": "Symptom graph alone", "oneshot": "Qwen one call (plain model + knowledge pack)", "graph+1": "Graph + one-call boost",
       "R": "Arm R (analyse, check, self-critique)", "graph+R": "Graph + arm R boost"}
n = len(CASES); f = lambda c: f"{c}/{n} ({100 * c / n:.0f} %)"
L = [f"# Well-explained problems vs first message ({n} real held-out cases, model {O.MODEL})", "",
     "Full report = first message + all observable facts from the thread (no cause, no fix), about 170 words. "
     f"Time {round((time.time() - t0) / 60)} min.", "", "| Method | Input | Right first | Top 3 |", "|---|---|---|---|"]
for m in meths:
    for kind in ("opener", "full"):
        v = [r[m] for r in rows if r["input"] == kind]
        L.append(f"| {lab[m]} | {'first message' if kind == 'opener' else 'full report'} | {f(sum(x == 1 for x in v))} | {f(sum(bool(x and x <= 3) for x in v))} |")
tag = O.MODEL.replace(":", "_").replace("/", "_")
(A / f"eval/full_reports_{tag}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
with open(A / f"eval/full_reports_{tag}.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, list(rows[0])); w.writeheader(); w.writerows(rows)
print("\n".join(L))
