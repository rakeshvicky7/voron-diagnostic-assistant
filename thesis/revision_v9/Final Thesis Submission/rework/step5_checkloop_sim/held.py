"""Held-out run, ONCE, with the design fixed on development: prior='mix', up to 3 checks, no early stop."""
import sys, json; sys.path.insert(0, '.')
import step5 as S
from math import comb
def mcnemar(b, c):
    n = b + c
    if n == 0: return 1.0
    k = min(b, c); return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)
H, D = S.held, S.dev
L = []
def P(s): print(s); L.append(s)
bf, bt = S.base(H)
P(f"Baseline M7 Qwen3.5 27B held-out: first {bf}/101, top3 {bt}/101")
rows = [("Reliable answers, no error, read once", dict(amode="det", err=0.0, verify=False, reps=1)),
        ("Reliable answers, 10% reading error, read once", dict(amode="det", err=0.1, verify=False, reps=50)),
        ("Reliable answers, 10% reading error, read twice (+third on conflict)", dict(amode="det", err=0.1, verify=True, reps=50)),
        ("Reliable answers, 20% reading error, read twice (+third)", dict(amode="det", err=0.2, verify=True, reps=50)),
        ("Fault shows symptom only sometimes (sampled), 10% error, read twice", dict(amode="samp", err=0.1, verify=True, reps=50))]
P("| Scenario | Dev first (43) | Held first (101) | Held top 3 | Held accepted first | readings/case |")
P("|---|---|---|---|---|---|")
for n, kw in rows:
    d = S.evaluate(D, K=3, pmode="mix", **kw); h = S.evaluate(H, K=3, pmode="mix", **kw)
    P(f"| {n} | {d['first']:.1f} | {h['first']:.1f} | {h['top3']:.1f} | {h['acc']:.1f} | {h['reads']/101:.1f} |")
# paired test for the deterministic, no-error case vs baseline
import random
rng = random.Random(0); b = c = 0
for cid in H:
    x = S.run_case(cid, 3, "mix", "det", 0.0, rng, verify=False)
    m7 = S.ALL[cid]['M7'][:1] == [S.ALL[cid]['primary']]
    b += x['first'] and not m7; c += (not x['first']) and m7
P(f"Paired vs M7 (reliable, no error): gained {b}, lost {c}, exact McNemar p = {mcnemar(b,c):.2g}")
json.dump(L, open("held_log.json", "w"), indent=0)
