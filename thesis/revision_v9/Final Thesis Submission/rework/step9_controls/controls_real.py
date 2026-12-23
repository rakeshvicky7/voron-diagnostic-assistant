"""Zero-check control on the 86 real-record cases (supervisor review 7). Reuses step7's definitions unchanged."""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "step7_real_answers"))
import step7 as T
S = T.S; cases = T.cases; mc = T.mcnemar
Z = {c: S.run_case(c, 0, "mix", "det", 0.0, random.Random(0), verify=False) for c in cases}
L = [f"# Zero-check control on the {len(cases)} real-record cases", "",
     "| Condition | Exact first | Top 3 | Accepted first |", "|---|---|---|---|"]
for name, R in [("M7 first report only", T.base), ("Loop, 0 checks (starting ranking)", Z), ("Loop R1, real-record answers", T.R1),
                ("Loop R2, up to 6 asked", T.R2), ("C1, all record symptoms", T.C1), ("Loop, simulated answers", T.sim)]:
    L.append(f"| {name} | {sum(R[c]['first'] for c in cases)} | {sum(R[c]['top3'] for c in cases)} | {sum(bool(R[c].get('acc')) for c in cases)} |")
L.append("")
for name, R in [("R1", T.R1), ("R2", T.R2), ("C1", T.C1), ("simulated", T.sim)]:
    g = sum(R[c]["first"] and not Z[c]["first"] for c in cases); l = sum(Z[c]["first"] and not R[c]["first"] for c in cases)
    L.append(f"{name} vs 0 checks (exact first): gained {g}, lost {l}, p = {mc(g, l):.3g}")
g = sum(Z[c]["first"] and not T.base[c]["first"] for c in cases); l = sum(T.base[c]["first"] and not Z[c]["first"] for c in cases)
L.append(f"0 checks vs M7 (exact first): gained {g}, lost {l}, p = {mc(g, l):.3g}")
ans = [c for c in cases if T.R1[c]["answered"] > 0]
L.append(f"Cases with >=1 answered check (R1): {len(ans)}; first: 0 checks {sum(Z[c]['first'] for c in ans)}, R1 {sum(T.R1[c]['first'] for c in ans)}, simulated {sum(T.sim[c]['first'] for c in ans)}")
noans = [c for c in cases if T.R1[c]["answered"] == 0]
L.append(f"Cases with no answered check: {len(noans)}; R1 first differs from 0 checks in {sum(T.R1[c]['first'] != Z[c]['first'] for c in noans)}")
open(os.path.join(HERE, "RESULTS_controls_real.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))
