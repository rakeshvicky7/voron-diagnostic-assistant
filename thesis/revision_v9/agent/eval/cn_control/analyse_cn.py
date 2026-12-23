"""Analysis of the cards-without-failure-modes control (arm CN). Run after the experiment:
    py -3.12 eval\cn_control\analyse_cn.py
Reads eval/results_raw_cn.jsonl (same-session runs of C, CN and optionally A) and prints the
paired comparisons fixed in eval/cn_control/protocol.md."""
import json, pathlib
from math import comb
E = pathlib.Path(__file__).resolve().parents[1]

def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)

R = {}
for l in open(E / "results_raw_cn.jsonl", encoding="utf-8"):
    d = json.loads(l); R[(d["arm"], d["case"])] = d
import csv
gt = {r["case_id"]: r["gt_primary"] for r in csv.DictReader(open(E.parents[0] / "evaluation" / "ground_truth.csv" if (E.parents[0] / "evaluation" / "ground_truth.csv").exists() else E.parents[1] / "evaluation" / "ground_truth.csv", encoding="utf-8"), delimiter=";")}
cases = sorted({c for (a, c) in R if a == "CN"})
exact3 = lambda a, c: gt[c] in R[(a, c)]["pred"][:3]
exact1 = lambda a, c: bool(R[(a, c)]["pred"]) and R[(a, c)]["pred"][0] == gt[c]
acc3 = lambda a, c: R[(a, c)]["top3"]
arms = [a for a in ("C", "CN", "A") if all((a, c) in R for c in cases)]
print("cases:", len(cases), "| arms complete:", arms)
groups = {"all": cases, "real": [c for c in cases if c.startswith("R")], "constructed": [c for c in cases if c.startswith("C")]}
for name, f in [("exact top-3 (primary)", exact3), ("accepted top-3", acc3), ("exact top-1", exact1)]:
    print("\n==", name)
    for x, y in [("C", "CN"), ("CN", "A"), ("C", "A")]:
        if x not in arms or y not in arms: continue
        for g, ids in groups.items():
            b = sum(f(x, c) and not f(y, c) for c in ids); cc = sum(f(y, c) and not f(x, c) for c in ids)
            print(f"{x} vs {y} [{g}, n={len(ids)}]: {x} {sum(f(x,c) for c in ids)}, {y} {sum(f(y,c) for c in ids)} | {x} only {b}, {y} only {cc} | exact McNemar p = {mcnemar(b, cc):.3f}")
print("\nNo valid component id:", {a: sum(not R[(a, c)]["pred"] for c in cases) for a in arms})
