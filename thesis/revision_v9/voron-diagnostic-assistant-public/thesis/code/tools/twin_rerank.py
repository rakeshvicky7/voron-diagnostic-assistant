"""Analysis-by-synthesis: the best top-3 model proposes, the virtual printer decides.

1. Candidates: Qwen 2.5 32B's top 3 parts for the case (saved answers; one call with the knowledge pack), the method with the best top 3.
2. Simulate: each candidate part is injected into the virtual printer at severities 0.3/0.5/0.7/0.9 and 2 seeds (8 runs).
3. Compare: what the simulated printer shows (its first sentence + all abnormal observations) is read into symptoms with the same
   word reader as the technician's text; fit = overlap of the two symptom sets (Jaccard) of the best run, -0.5 if the fault
   leaves the simulated printer looking normal (the twin cannot reproduce it). This is the server's match_scenario rule,
   written before this test; nothing was tuned on these cases.
4. Rank: candidates are re-ordered by fit only when the best fit beats Qwen's first choice by more than MARGIN (0.10, fixed in
   advance); otherwise Qwen's order stays. Parts the twin does not cover keep their place.
Inputs: eval/full_reports_qwen2.5_32b-instruct.csv (86 real held-out cases, first message and full report).
Run:  py -3.12 tools\\twin_rerank.py      -> eval/twin_rerank.md / .csv
"""
import os, sys, csv, json, pathlib, collections
os.environ.setdefault("STUB", "1"); os.environ["FMEA_NO_LEARN"] = "1"; os.environ.setdefault("PYTHONHASHSEED", "0")
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea.engine import link
from fmea import evaluate as EV
from twin.virtual_printer import VirtualPrinter, PARTS as TP
from assistant_v2.reasoner import NORMAL
from assistant_v2.server import SHOW_LABEL, SHOW_SKIP
MARGIN = 0.10
CASES = json.loads((A / "evaluation/full_reports.json").read_text(encoding="utf-8"))
S = EV.load(); OPEN = {cid: t for s in S for cid, t, ok, p in S[s]}
_sim = {}
def sim_symptoms(part):
    """All 8 simulated runs of this fault: (symptom set, looks faulty?)."""
    if part not in _sim:
        runs = []
        for sev in (0.3, 0.5, 0.7, 0.9):
            for seed in (1, 2):
                vp = VirtualPrinter(part, sev, seed); says = vp.describe(); o, _ = vp.observations()
                shows = [SHOW_LABEL[k] + ": " + str(v).lower() for k, v in o.items() if k in SHOW_LABEL and v not in NORMAL and v not in SHOW_SKIP]
                runs.append(({x for x, c in link(says + ". " + ". ".join(shows)).items() if c > 0},
                             not says.startswith(("Everything looks normal", "Something seems slightly off"))))
        _sim[part] = runs
    return _sim[part]
def fit(part, seen):
    if part not in TP: return None
    return max(len(sym & seen) / max(1, len(sym | seen)) + (0.0 if vis else -0.5) for sym, vis in sim_symptoms(part))
def rk(parts, ok): return next((i + 1 for i, p in enumerate(parts) if p in ok), None)

rows = []
qwen = list(csv.DictReader(open(A / "eval/full_reports_qwen2.5_32b-instruct.csv", encoding="utf-8")))
for r in qwen:
    cid = r["id"]; ok = set(CASES[cid]["accepted"]); text = OPEN[cid] if r["input"] == "opener" else CASES[cid]["report"]
    cand = r["oneshot_top3"].split(); seen = {x for x, c in link(text).items() if c > 0}
    fits = {p: fit(p, seen) for p in cand}
    new = list(cand)
    scored = [p for p in cand if fits[p] is not None]
    if scored:
        best = max(scored, key=lambda p: fits[p])
        base = fits[cand[0]] if fits[cand[0]] is not None else -9
        if best != cand[0] and fits[best] > base + MARGIN:
            new = [best] + [p for p in cand if p != best]
    rows.append({"id": cid, "input": r["input"], "qwen": rk(cand, ok), "twin": rk(new, ok), "changed": new != cand,
                 "qwen_top3": " ".join(cand), "twin_top3": " ".join(new), "fits": json.dumps({p: (round(f, 2) if f is not None else None) for p, f in fits.items()}),
                 "n_symptoms": len(seen)})
L = ["# Analysis-by-synthesis: Qwen 32B proposes, the virtual printer decides", "",
     "86 real held-out cases. Candidates: Qwen 2.5 32B top 3 (one call, knowledge pack). Rule fixed in advance (see tools/twin_rerank.py).", "",
     "| Input | Qwen 32B right first | Qwen + twin right first | Top 3 (same candidates) | Re-ordered | Twin moved right part up / down |", "|---|---|---|---|---|---|"]
for kind, lab in (("opener", "First message"), ("full", "Well-explained report")):
    v = [x for x in rows if x["input"] == kind]; n = len(v)
    up = sum(x["twin"] == 1 and x["qwen"] != 1 for x in v); dn = sum(x["qwen"] == 1 and x["twin"] != 1 for x in v)
    L.append(f"| {lab} | {sum(x['qwen'] == 1 for x in v)}/{n} | {sum(x['twin'] == 1 for x in v)}/{n} | {sum(bool(x['qwen'] and x['qwen'] <= 3) for x in v)}/{n} | {sum(x['changed'] for x in v)} | {up} / {dn} |")
(A / "eval/twin_rerank.md").write_text("\n".join(L) + "\n", encoding="utf-8")
with open(A / "eval/twin_rerank.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, list(rows[0])); w.writeheader(); w.writerows(rows)
print("\n".join(L))
