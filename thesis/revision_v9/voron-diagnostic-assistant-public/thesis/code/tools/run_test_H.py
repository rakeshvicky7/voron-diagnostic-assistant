"""ONE run of the locked test batch H (H40-H71): symptom graph as in the thesis vs with the two knowledge rules.
Settings were frozen on the development cases before this run: F_CFG=2 (rule A), F_UP=0.1 (rule B). No language model (STUB=1).
Writes eval/test_H_results.md and eval/test_H_cases.csv."""
import os, sys, json, subprocess, hashlib, pathlib, csv, math
A = pathlib.Path(__file__).resolve().parents[1]
lock = (A / "data/heldout_cases_batch6.lock").read_text().split()[0]
assert hashlib.sha256((A / "data/heldout_cases_batch6.json").read_bytes()).hexdigest() == lock, "batch H was changed after locking"
code = r'''
import sys, json; sys.path.insert(0, "src")
from fmea import engine as E, evaluate as EV
out = {}
for cid, text, ok, prim in EV.load()["test_H"]:
    r = [p for p, _ in E.rank_text(text, 5)]
    out[cid] = {"top": r[:3], "t1": r[0] in ok, "t2": any(x in ok for x in r[:2]), "t3": any(x in ok for x in r[:3]), "sym": [s for s, v in E.link(text).items() if v > 0]}
print(json.dumps(out))
'''
def run(cfg, up):
    env = dict(os.environ, STUB="1", PYTHONHASHSEED="0", F_CFG=str(cfg), F_UP=str(up))
    return json.loads(subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, text=True, cwd=A).stdout.strip().splitlines()[-1])
base, rules = run(1, 0), run(2, 0.1)
cases = {c["id"]: c for c in json.loads((A / "data/heldout_cases_batch6.json").read_text(encoding="utf-8"))}
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; w = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d; return max(0, c - w), min(1, c + w)
def mcn(a, b):
    o1 = sum(x and not y for x, y in zip(a, b)); o2 = sum(y and not x for x, y in zip(a, b)); n = o1 + o2
    return o1, o2, (1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(o1, o2) + 1)) / 2 ** n))
n = len(base); ids = sorted(base, key=lambda x: int(x[1:]))
L = ["# Test batch H (32 new real cases, locked 26 Nov 2026): one run", "",
     "Symptom graph only (no language model). 'Rules' = rule A (configuration more likely after 'since build' / 'after a config change', factor 2) + rule B (shared supplier, weight 0.1), frozen on the development cases before this run.", "",
     "| Version | Right first | Within 2 checks | Top 3 |", "|---|---|---|---|"]
for name, R in (("Symptom graph (thesis version)", base), ("Symptom graph + knowledge rules", rules)):
    row = f"| {name} |"
    for k in ("t1", "t2", "t3"):
        s = sum(R[c][k] for c in ids); lo, hi = wilson(s, n); row += f" {s}/{n} ({100*s/n:.0f} %, 95 % {100*lo:.0f}-{100*hi:.0f}) |"
    L.append(row)
for k, lab in (("t1", "right first"), ("t3", "top 3")):
    o1, o2, p = mcn([rules[c][k] for c in ids], [base[c][k] for c in ids]); L.append(f"\nRules vs thesis version, {lab}: rules right where thesis wrong {o1}, the reverse {o2}, exact McNemar p = {p:.3f}")
with open(A / "eval/test_H_cases.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["id", "answer", "accepted", "graph_top3", "graph_rank_ok", "rules_top3", "rules_rank_ok", "symptoms_read", "opener"])
    rk = lambda R, c: next((i + 1 for i, p in enumerate(R[c]["top"]) if p in cases[c]["ok"]), "")
    for c in ids: w.writerow([c, cases[c]["part"], " ".join(cases[c]["ok"]), " ".join(base[c]["top"]), rk(base, c), " ".join(rules[c]["top"]), rk(rules, c), " ".join(base[c]["sym"]), cases[c]["opener"]])
(A / "eval/test_H_results.md").write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L))
