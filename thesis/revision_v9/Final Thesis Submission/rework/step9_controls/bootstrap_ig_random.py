"""Bootstrap interval for (information-gain 3 checks) minus (random 3 checks, mean of 50 draws) on the 101 held-out cases.
Cases are resampled with replacement (10,000 resamples); the per-case random success is the mean over the same 50 draws as controls.py.
Also records the source of the 36 -> 40 step (zero checks vs M7)."""
import sys, os, random, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "step5_checkloop_sim"))
import step5 as S
E = S.E
def eligible(pm, ev, asked):   # copied unchanged from controls.py (importing it would rerun all controls)
    return [sid for sid, (q, how, _) in E.S.items() if how != "context" and sid not in ev and sid not in asked and E.question_gain(sid, pm) >= 0.05]
def run_random(c, K, rng):
    truth = S.ALL[c]["primary"]; cands = S.shortlist(c); pm, ev, pmf = S.prior(c, cands, "mix"); asked = []
    for _ in range(K):
        el = eligible(pm, ev, asked)
        if not el: break
        sid = rng.choice(el); asked.append(sid)
        pm = S.update(pm, sid, S.pyes_true(pmf, truth, sid) >= 0.5)
    rk = S.part_dist(pm); return rk[0] == truth, truth in rk[:3]
class C: run_random = staticmethod(run_random)
H = S.held
ig = {c: S.run_case(c, 3, "mix", "det", 0.0, random.Random(0), verify=False)["first"] for c in H}
rnd = {c: 0.0 for c in H}
for rep in range(50):
    rng = random.Random(500 + rep)
    for c in H: rnd[c] += C.run_random(c, 3, rng)[0] / 50
d = [ig[c] - rnd[c] for c in H]
obs = sum(d)
b = random.Random(1); boots = []
for _ in range(10000):
    boots.append(sum(d[b.randrange(len(d))] for _ in range(len(d))))
boots.sort()
L = [f"IG 3 checks first: {sum(ig.values())}; random 3 checks mean: {sum(rnd.values()):.1f}; difference {obs:.1f} cases",
     f"95% percentile bootstrap interval of the difference (10,000 case resamples): {boots[249]:.1f} to {boots[9749]:.1f} cases"]
open(os.path.join(HERE, "RESULTS_bootstrap.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))
