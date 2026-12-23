"""Step 9 (post hoc controls requested by the review, design unchanged):
 (a) zero checks: the loop's starting ranking alone (shortlist + 'mix' prior, no check);
 (b) random checks: up to 3 checks drawn at random from the eligible symptoms instead of by information gain (50 repetitions);
 (c) the same with one check and two checks; (d) accepted-first decomposition of the 101 held-out results."""
import os as _os
_ROOT = _os.environ.get("THESIS_ROOT", _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "..")))  # folder that contains "Final Thesis Submission"
import sys, random, math, collections, json
sys.path.insert(0, _ROOT + "/Final Thesis Submission/rework/step5_checkloop_sim")
import step5 as S
E = S.E
OUT = _ROOT + "/Final Thesis Submission/rework/step9_controls/"
H = S.held; D = S.dev
def mc(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
def eligible(pm, ev, asked):
    # same pool as the information-gain choice: not context, not stated, not asked, and informative at all (gain >= 0.05)
    return [sid for sid, (q, how, _) in E.S.items() if how != "context" and sid not in ev and sid not in asked and E.question_gain(sid, pm) >= 0.05]
def run_random(c, K, rng):
    truth = S.ALL[c]["primary"]; cands = S.shortlist(c); pm, ev, pmf = S.prior(c, cands, "mix"); asked = []
    for _ in range(K):
        el = eligible(pm, ev, asked)
        if not el: break
        sid = rng.choice(el); asked.append(sid)
        pm = S.update(pm, sid, S.pyes_true(pmf, truth, sid) >= 0.5)
    rk = S.part_dist(pm); return rk[0] == truth, truth in rk[:3]
L = []
def P(s): print(s); L.append(s)
base = {c: S.ALL[c]["M7"][:1] == [S.ALL[c]["primary"]] for c in H}
P("| Condition (101 held-out, reliable answers) | First | Top 3 | vs M7 first (gained/lost, p) |"); P("|---|---|---|---|")
P(f"| M7 final ranking (baseline) | {sum(base.values())} | {sum(S.ALL[c]['primary'] in S.ALL[c]['M7'][:3] for c in H)} | – |")
for K in [0, 1, 2, 3]:
    r = {c: S.run_case(c, K, "mix", "det", 0.0, random.Random(0), verify=False) for c in H}
    g = sum(r[c]["first"] and not base[c] for c in H); l = sum(base[c] and not r[c]["first"] for c in H)
    P(f"| Loop, {K} information-gain checks | {sum(r[c]['first'] for c in H)} | {sum(r[c]['top3'] for c in H)} | {g}/{l}, p = {mc(g, l):.2g} |")
    if K == 0: zero = r
    if K == 3: ig3 = r
for K in [1, 2, 3]:
    f = t = 0
    for rep in range(50):
        rng = random.Random(500 + rep)
        for c in H:
            a, b = run_random(c, K, rng); f += a; t += b
    P(f"| Loop, {K} random checks (mean of 50) | {f/50:.1f} | {t/50:.1f} | – |")
# paired: IG3 vs zero, IG3 vs random (one representative draw per rep summarised as mean difference)
g = sum(ig3[c]["first"] and not zero[c]["first"] for c in H); l = sum(zero[c]["first"] and not ig3[c]["first"] for c in H)
P(f"\nInformation-gain 3 checks vs zero checks (first): gained {g}, lost {l}, p = {mc(g, l):.2g}")
wins = 0
for rep in range(50):
    rng = random.Random(500 + rep); f = sum(run_random(c, 3, rng)[0] for c in H); wins += 61 > f
P(f"Information-gain 3 checks (61) beat random 3 checks in {wins} of 50 draws")
# development for reference
P(f"Development: 0 checks {sum(S.run_case(c,0,'mix','det',0.0,random.Random(0),False)['first'] for c in D)}/43; 3 checks {sum(ig3_d['first'] for ig3_d in [S.run_case(c,3,'mix','det',0.0,random.Random(0),False) for c in D])}/43; M7 {sum(S.ALL[c]['M7'][:1]==[S.ALL[c]['primary']] for c in D)}/43")
# (d) accepted-first decomposition
cat = collections.Counter()
for c in H:
    x = ig3[c]; t = S.ALL[c]["primary"]; acc = x.get("acc")
    if x["first"]: cat["exact first"] += 1
    else:
        on = t in S.shortlist(c)
        cat[("accepted alternative first" if acc else "wrong first") + (" (confirmed part on shortlist)" if on else " (confirmed part not on shortlist)")] += 1
P("\nAccepted-first decomposition (reliable answers): " + json.dumps(dict(cat)))
open(OUT + "RESULTS_controls.md", "w").write("\n".join(L) + "\n")
