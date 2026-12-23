"""Post hoc label sensitivity of the Study 5 check loop (supporting the statement in Section 3.4.4).
Subsets as in agent/tools/rescore.py (real, high-confidence labels) and Appendix G (17 disputed held-out labels).
Reliable simulated answers, 3 checks, design as fixed on the development cases. No model is called."""
import os, sys, json, glob, re, random, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path(os.environ.get("THESIS_ROOT", HERE.parents[2]))
sys.path.insert(0, str(HERE.parent / "step5_checkloop_sim"))
import step5 as S
from openpyxl import load_workbook
def mc(b, c):
    n = b + c; return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
def strength(t):
    t = (t or "").lower()
    return "constructed" if t.startswith("constructed") else "medium-high" if t.startswith("medium-high") else "high" if t.startswith("high") else "medium" if t.startswith("medium") else "?"
ST = {}
for f in glob.glob(str(ROOT / "agent" / "data" / "heldout_cases*.json")):
    for x in json.load(open(f, encoding="utf-8")): ST[x["id"]] = strength(x.get("evidence"))
ws = load_workbook(ROOT / "agent" / "evaluation" / "Test_Set_v2.xlsx")["Test_Cases"]
for r in list(ws.iter_rows(values_only=True))[1:]:
    if r[0]: ST[r[0]] = strength(r[10])
H = S.held
DISPUTED = set("C24 H12 H15 H17 H22 H23 H41 R16 R17 R20 H24 H28 H44 H47 H57 H64 R19".split())
real = [c for c in H if ST.get(c) not in ("constructed", None)]
subsets = [("all held-out", H), ("without disputed labels", [c for c in H if c not in DISPUTED]),
           ("real reports only", real), ("high-confidence labels only", [c for c in real if ST.get(c) == "high"]),
           ("final batch (test_H)", [c for c in H if S.ALL[c]["set"] == "test_H"])]
L3 = {c: S.run_case(c, 3, "mix", "det", 0.0, random.Random(0), verify=False)["first"] for c in H}
L0 = {c: S.run_case(c, 0, "mix", "det", 0.0, random.Random(0), verify=False)["first"] for c in H}
M7 = {c: S.ALL[c]["M7"][:1] == [S.ALL[c]["primary"]] for c in H}
out = ["| Subset | n | M7 first | No check | Loop, 3 checks | Loop vs no check (gained/lost, p) |", "|---|---|---|---|---|---|"]
for name, cs in subsets:
    g = sum(L3[c] and not L0[c] for c in cs); l = sum(L0[c] and not L3[c] for c in cs)
    out.append(f"| {name} | {len(cs)} | {sum(M7[c] for c in cs)} | {sum(L0[c] for c in cs)} | {sum(L3[c] for c in cs)} | {g}/{l}, p = {mc(g, l):.2g} |")
(HERE / "RESULTS_loop_label_sensitivity.md").write_text("\n".join(out) + "\n"); print("\n".join(out))
