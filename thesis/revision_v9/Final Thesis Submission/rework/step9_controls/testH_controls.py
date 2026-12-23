"""Supervisor review 10: zero-check and random-check controls on the final batch (test_H, 32 cases); no-check accepted first on 101."""
import sys, os, random, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "step5_checkloop_sim"))
import step5 as S
E = S.E
def mc(b, c):
    n = b + c; return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
def run_random(c, K, rng):   # identical to controls.py
    truth = S.ALL[c]["primary"]; pm, ev, pmf = S.prior(c, S.shortlist(c), "mix"); asked = []
    for _ in range(K):
        el = [s for s, (q, how, _) in E.S.items() if how != "context" and s not in ev and s not in asked and E.question_gain(s, pm) >= 0.05]
        if not el: break
        s = rng.choice(el); asked.append(s); pm = S.update(pm, s, S.pyes_true(pmf, truth, s) >= 0.5)
    rk = S.part_dist(pm); return rk[0] == truth, truth in rk[:3]
TH = [c for c in S.held if S.ALL[c]["set"] == "test_H"]; pr = lambda c: S.ALL[c]["primary"]
Z = {c: S.run_case(c, 0, "mix", "det", 0.0, random.Random(0), verify=False) for c in S.held}
I = {c: S.run_case(c, 3, "mix", "det", 0.0, random.Random(0), verify=False) for c in S.held}
f = t = 0
for rep in range(50):
    rng = random.Random(500 + rep)
    for c in TH: a, b = run_random(c, 3, rng); f += a; t += b
g = sum(I[c]["first"] and not Z[c]["first"] for c in TH); l = sum(Z[c]["first"] and not I[c]["first"] for c in TH)
L = [f"test_H (32): M7 {sum(S.ALL[c]['M7'][:1]==[pr(c)] for c in TH)}; no check {sum(Z[c]['first'] for c in TH)} (top3 {sum(Z[c]['top3'] for c in TH)}); "
     f"random 3 {f/50:.1f} (top3 {t/50:.1f}); chosen 3 {sum(I[c]['first'] for c in TH)} (top3 {sum(I[c]['top3'] for c in TH)}); chosen vs no check {g}/{l}, p = {mc(g, l):.3g}",
     f"All 101: accepted first, no check {sum(bool(Z[c].get('acc')) for c in S.held)}; chosen {sum(bool(I[c].get('acc')) for c in S.held)}"]
open(os.path.join(HERE, "RESULTS_testH_controls.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))
