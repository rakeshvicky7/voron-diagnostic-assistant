"""Post hoc (supervisor review 9): what do the failure model's three added parts contribute?
(a) how many of the loop's 61 first-rank successes are parts that only the failure model put on the shortlist;
(b) the loop with the language model's candidates only (no failure-model additions), same design otherwise."""
import sys, os, random, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "step5_checkloop_sim"))
import step5 as S
H = S.held
def mc(b, c):
    n = b + c; return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
pr = lambda c: S.ALL[c]["primary"]
full = {c: S.run_case(c, 3, "mix", "det", 0.0, random.Random(0), verify=False) for c in H}
only_m5 = [c for c in H if full[c]["first"] and pr(c) not in S.SL[c]["init"]]
L = [f"Loop (joint shortlist) first: {sum(full[c]['first'] for c in H)}; of these, confirmed part only on the shortlist through the failure model: {len(only_m5)} {only_m5}"]
orig = S.shortlist
S.shortlist = lambda c: S.SL[c]["init"] or orig(c)          # empty LLM list (no output) falls back to the joint list
llm = {c: S.run_case(c, 3, "mix", "det", 0.0, random.Random(0), verify=False) for c in H}
zero = {c: S.run_case(c, 0, "mix", "det", 0.0, random.Random(0), verify=False) for c in H}
S.shortlist = orig
g = sum(full[c]["first"] and not llm[c]["first"] for c in H); l = sum(llm[c]["first"] and not full[c]["first"] for c in H)
L.append(f"Loop with LLM candidates only: first {sum(llm[c]['first'] for c in H)}, top 3 {sum(llm[c]['top3'] for c in H)}; zero checks {sum(zero[c]['first'] for c in H)}")
L.append(f"Joint vs LLM-only shortlist (first): {g} / {l}, p = {mc(g, l):.3g}")
L.append(f"Joint shortlist top 3: {sum(full[c]['top3'] for c in H)}")
open(os.path.join(HERE, "RESULTS_shortlist_ablation.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))
