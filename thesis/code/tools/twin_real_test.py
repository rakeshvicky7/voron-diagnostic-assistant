"""Real-case test of twin-based diagnosis.

Observations extracted from each report by Qwen 2.5 32B (evaluation/twin_obs_<model>.json, tools/extract_twin_obs.py) are
diagnosed by the virtual printer (src/twin/diagnose.py). Compared on the same cases with:
  graph        symptom graph alone (word reading)
  qwen         Qwen 32B, one call with the knowledge pack (eval/full_reports_qwen2.5_32b-instruct.csv; 86 cases)
  twin         twin diagnosis alone
  qwen>twin    the user's design: Qwen proposes its top 3, the twin orders them by posterior (ties keep Qwen's order)
Rules fixed before the run. Use --set dev for the development cases (the only cases on which the twin may be improved).
Run: py -3.12 tools\\twin_real_test.py [--set dev|held] [--obs evaluation/twin_obs_qwen2.5_32b-instruct.json]
     -> eval/twin_real_<set>.md / .csv
"""
import os, sys, csv, json, pathlib, collections
os.environ.setdefault("STUB", "1"); os.environ["FMEA_NO_LEARN"] = "1"; os.environ.setdefault("PYTHONHASHSEED", "0")
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import engine as E, evaluate as EV
from twin.diagnose import Diagnoser, from_log
from twin.sim_log import write_log
LOG = "--log" in sys.argv     # add a simulated machine log of the true fault (optimistic: the twin wrote it); log facts fill only slots the report left open
args = sys.argv[1:]; opt = lambda n, d: args[args.index(n) + 1] if n in args else d
SET = opt("--set", "held"); OBS = json.loads((A / opt("--obs", "evaluation/twin_obs_qwen2.5_32b-instruct.json")).read_text(encoding="utf-8"))
SETS = {"dev": ("practice", "test_A"), "held": ("test_B", "test_C", "test_D", "test_E", "test_F", "test_G", "test_H")}[SET]
S = EV.load(); FULL = json.loads((A / "evaluation/full_reports.json").read_text(encoding="utf-8"))
QW = {}
try:
    for r in csv.DictReader(open(A / "eval/full_reports_qwen2.5_32b-instruct.csv", encoding="utf-8")): QW[(r["id"], r["input"])] = r["oneshot_top3"].split()
except FileNotFoundError: pass
DG = {}
def diag(settings):
    k = tuple(sorted(settings.items()))
    if k not in DG: DG[k] = Diagnoser(dict(settings))
    return DG[k]
def rk(parts, ok): return next((i + 1 for i, p in enumerate(parts) if p in ok), None)

rows = []
for s in SETS:
    for cid, text, ok, prim in S[s]:
        for kind in ("opener", "full"):
            key = f"{cid}|{kind}"
            if key not in OBS: continue
            x = OBS[key]
            if LOG:
                lo, lm = from_log(write_log(prim, cid))
                x = {**x, "obs": {**lo, **{k: v for k, v in x["obs"].items() if v != "unknown"}}, "meas": {**lm, **x["meas"]}}
            full_text = text if kind == "opener" else FULL[cid]["report"]
            d = diag(x.get("settings", {})); r = d.rank(x["obs"], x["meas"], 31)
            twin = [p for p, *_ in r if p != "healthy"]; post = {p: pr for p, pr, *_ in r}
            g = [p for p, _ in E.rank_text(full_text, 5)]
            row = {"id": cid, "set": s, "input": kind, "answer": prim, "n_obs": len(x["obs"]) - sum(v == "unknown" for v in x["obs"].values()),
                   "n_meas": len(x["meas"]), "graph": rk(g, ok), "twin": rk(twin, ok), "twin_top3": " ".join(twin[:3]),
                   "twin_p1": round(r[0][1], 3), "healthy_first": r[0][0] == "healthy"}
            q = QW.get((cid, kind))
            if q:
                order = sorted(q, key=lambda p: (-round(post.get(p, 0), 3), q.index(p)))
                row.update({"qwen": rk(q, ok), "qwen>twin": rk(order, ok), "qwen_top3": " ".join(q)})
            rows.append(row)
L = [f"# Twin-based diagnosis on real cases ({SET}{', + simulated machine log' if LOG else ''})", "", "Observations extracted by the language model; twin diagnosis by src/twin/diagnose.py. Rules fixed before the run.", ""]
for kind, lab in (("opener", "First message"), ("full", "Well-explained report (thread facts)")):
    v = [r for r in rows if r["input"] == kind]
    if not v: continue
    L += [f"## {lab} ({len(v)} cases)", "", f"Observations filled per case: mean {sum(r['n_obs'] for r in v)/len(v):.1f}; numbers: mean {sum(r['n_meas'] for r in v)/len(v):.1f}.", "",
          "| Method | Right first | Top 3 |", "|---|---|---|"]
    for m, lab2 in (("graph", "Symptom graph (words)"), ("qwen", "Qwen 32B one call"), ("twin", "Twin diagnosis"), ("qwen>twin", "Qwen top 3, ordered by the twin")):
        w = [r for r in v if m in r]
        if not w: continue
        L.append(f"| {lab2}{'' if len(w) == len(v) else f' (n={len(w)})'} | {sum(r[m] == 1 for r in w)}/{len(w)} ({100*sum(r[m] == 1 for r in w)/len(w):.0f} %) | {sum(bool(r[m] and r[m] <= 3) for r in w)}/{len(w)} ({100*sum(bool(r[m] and r[m] <= 3) for r in w)/len(w):.0f} %) |")
    L += ["", f"Twin put 'healthy printer' first (the observations look normal to it) in {sum(r['healthy_first'] for r in v)} cases.", ""]
(A / f"eval/twin_real_{SET}{'_log' if LOG else ''}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
if rows:
    with open(A / f"eval/twin_real_{SET}{'_log' if LOG else ''}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, sorted({k for r in rows for k in r})); w.writeheader(); w.writerows(rows)
print("\n".join(L))
