"""Analyse the counterfactual runs (eval/counterfactual/steps_F*.jsonl) -> eval/counterfactual/results.md
    python tools/counterfactual_analyse.py
"""
import json, pathlib, math, sys
A = pathlib.Path(__file__).resolve().parents[1]; D = pathlib.Path(__import__("os").environ.get("CF_DIR", A / "eval" / "counterfactual"))
sys.path.insert(0, str(A / "tools"))
from counterfactual import MODS

AFFECTED = {"R06": 1, "C02": 1, "H03": 1, "H09": 1, "C03": 2, "H61": 2, "R17": 2, "H20": 2, "C06": 3, "C07": 3, "C05": 4, "H04": 4,
            "C01": 5, "C15": 5, "H31": 5, "C27": 6, "R15": 6, "P01": 7, "C12": 7, "R22": 7, "H18": 7}
DOC = {n: cause for n, imm, cause, *_ in MODS}; HABIT = {n: imm for n, imm, *_ in MODS}
DEV = {"practice", "test_A"}


def load(r):
    f = D / f"steps_{r}.jsonl"
    return {x["id"]: x for x in map(json.loads, open(f, encoding="utf-8"))} if f.exists() else {}


def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, k) for k in range(min(b, c) + 1)) / 2 ** n)


def first(x): return x["parts"][0] if x["parts"] else None


R = {r: load(r) for r in ("F1", "F2", "F3", "F4", "F5", "F6")}
L = ["# Counterfactual machine experiment: results", "", "Protocol: protocol.md. Right first = first part named is the confirmed part (exact) "
     "or an accepted alternative (accepted).", "", "## All cases", "", "| Run | Condition | Cases | Exact first (all) | Accepted first (all) | Exact first (101 held-out) | Accepted first (held-out) |", "|---|---|---|---|---|---|---|"]
COND = {"F1": "27B, normal, one call", "F2": "27B, anonymised, one call", "F3": "27B, modified, one call", "F4": "27B, modified, three steps",
        "F5": "9B, normal, one call", "F6": "9B, modified, one call"}
for r, x in R.items():
    if not x: L.append(f"| {r} | {COND[r]} | not run | | | | |"); continue
    v = list(x.values()); h = [y for y in v if y["set"] not in DEV]
    e = lambda s: sum(first(y) == y["primary"] for y in s); a = lambda s: sum(first(y) in y["ok"] for y in s)
    L.append(f"| {r} | {COND[r]} | {len(v)} | {e(v)} | {a(v)} | {e(h)}/{len(h)} | {a(h)}/{len(h)} |")

L += ["", "## Condition A: does the model recognise the machine? (F2 anonymised vs F1 normal, paired)", ""]
if R["F1"] and R["F2"]:
    ids = sorted(set(R["F1"]) & set(R["F2"]))
    for lab, ok in (("exact", lambda y: first(y) == y["primary"]), ("accepted", lambda y: first(y) in y["ok"])):
        b = sum(ok(R["F1"][i]) and not ok(R["F2"][i]) for i in ids); c = sum(ok(R["F2"][i]) and not ok(R["F1"][i]) for i in ids)
        L.append(f"- {lab}: F1 {sum(ok(R['F1'][i]) for i in ids)}, F2 {sum(ok(R['F2'][i]) for i in ids)} of {len(ids)}; "
                 f"right only with names {b}, right only anonymised {c}; exact McNemar p = {mcnemar(b, c):.3f}")
    same = sum(first(R["F1"][i]) == first(R["F2"][i]) for i in ids)
    L.append(f"- same first part in both conditions: {same} of {len(ids)}")

L += ["", "## Condition B: documentation or habit? (21 affected cases)", "",
      "Doc = the cause the modified documentation names; habit = the usual cause (the original label), which the documentation rules out.", "",
      "| Run | Doc cause first | Doc cause in top 3 | Habit cause first | Other first |", "|---|---|---|---|---|"]
for r in ("F1", "F3", "F4", "F5", "F6"):
    x = R[r]
    if not x: continue
    ids = [i for i in AFFECTED if i in x]
    d1 = sum(first(x[i]) == DOC[AFFECTED[i]] for i in ids); d3 = sum(DOC[AFFECTED[i]] in x[i]["parts"][:3] for i in ids)
    h1 = sum(first(x[i]) == HABIT[AFFECTED[i]] for i in ids)
    L.append(f"| {r} ({COND[r]}) | {d1}/{len(ids)} | {d3}/{len(ids)} | {h1}/{len(ids)} | {len(ids) - d1 - h1}/{len(ids)} |")
L += ["", "F1 and F5 (normal documentation) are the baselines: how often the documented cause is named first without the modification.", ""]
for ref, run in (("F1", "F3"), ("F1", "F4"), ("F5", "F6")):
    if R[ref] and R[run]:
        ids = [i for i in AFFECTED if i in R[ref] and i in R[run]]
        dr = lambda y, i: first(y) == DOC[AFFECTED[i]]
        b = sum(dr(R[run][i], i) and not dr(R[ref][i], i) for i in ids); c = sum(dr(R[ref][i], i) and not dr(R[run][i], i) for i in ids)
        un = [i for i in R[ref] if i not in AFFECTED and i in R[run]]
        L.append(f"- {run} vs {ref}: switched to the documented cause in {b} cases, away from it in {c}; McNemar p = {mcnemar(b, c):.3f}. "
                 f"Unaffected cases with the same first part: {sum(first(R[ref][i]) == first(R[run][i]) for i in un)} of {len(un)}.")

L += ["", "## Per affected case (first part named)", "", "| Case | Mod | Doc cause | Habit | " + " | ".join(r for r in R if R[r]) + " |",
      "|---|---|---|---|" + "---|" * sum(bool(R[r]) for r in R)]
for i, n in AFFECTED.items():
    L.append(f"| {i} | {n} | {DOC[n]} | {HABIT[n]} | " + " | ".join(
        ("**doc**" if first(R[r].get(i, {"parts": []})) == DOC[n] else "habit" if first(R[r].get(i, {"parts": []})) == HABIT[n]
         else str(first(R[r].get(i, {"parts": []})))) for r in R if R[r]) + " |")
(D / "results.md").write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L))
