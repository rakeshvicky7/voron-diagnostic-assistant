"""Step 6 (offline): does a history prior (how often each part was the confirmed fault) improve the check loop?
History source: the 43 DEVELOPMENT cases only (never the 101 held-out cases).
Prior: each part's weight in the loop's starting distribution is multiplied by f(part)^beta,
       f = (count + alpha) / (N + alpha * 31)  (smoothed frequency).
Strength beta chosen on development with leave-one-out (each dev case scored with history from the other 42),
then held-out is run once with history from all 43 dev cases. Everything else as in step 5 (prior 'mix', 3 checks).
"""
import os as _os
_ROOT = _os.environ.get("THESIS_ROOT", _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "..")))  # folder that contains "Final Thesis Submission"
import sys, json, random, collections
sys.path.insert(0, _ROOT + "/Final Thesis Submission/rework/step5_checkloop_sim")
import step5 as S
from math import comb
E = S.E
OUT = _ROOT + "/Final Thesis Submission/rework/step6_history/"
PARTS = sorted({m['part'] for m in E.MODES.values()})
ALPHA = 1.0
_orig_prior = S.prior
HIST = {"freq": None, "beta": 0.0}

def freq_from(cases):
    cnt = collections.Counter(S.ALL[c]['primary'] for c in cases)
    n = len(cases)
    return {p: (cnt[p] + ALPHA) / (n + ALPHA * len(PARTS)) for p in PARTS}

def prior_hist(c, cands, mode):
    pm, ev, pmfull = _orig_prior(c, cands, mode)
    if HIST["beta"] == 0 or HIST["freq"] is None: return pm, ev, pmfull
    f = HIST["freq"]
    out = {m: v * f[E.MODES[m]['part']] ** HIST["beta"] for m, v in pm.items()}
    z = sum(out.values()); return {m: v / z for m, v in out.items()}, ev, pmfull
S.prior = prior_hist

def score(cases, beta, freq_fn, **kw):
    tot = collections.Counter(); reps = kw.pop("reps", 1)
    for r in range(reps):
        rng = random.Random(1000 + r)
        for c in cases:
            HIST["beta"] = beta; HIST["freq"] = freq_fn(c)
            x = S.run_case(c, 3, "mix", kw.get("amode", "det"), kw.get("err", 0.0), rng, kw.get("verify", False))
            for k in ("first", "top3", "acc"): tot[k] += x[k]
    return {k: v / reps for k, v in tot.items()}

def mcnemar(b, c):
    n = b + c
    if n == 0: return 1.0
    k = min(b, c); return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)

if __name__ == "__main__":
    L = []
    def P(s): print(s); L.append(s)
    dev, held = S.dev, S.held
    fd = collections.Counter(S.ALL[c]['primary'] for c in dev)
    P(f"Development history: {len(dev)} cases, {len(fd)} distinct parts; most common: {fd.most_common(6)}")
    P("\n## Strength chosen on development (leave-one-out history), reliable answers, 3 checks")
    best = None
    for beta in [0.0, 0.25, 0.5, 1.0]:
        r = score(dev, beta, lambda c: freq_from([d for d in dev if d != c]))
        P(f"beta={beta}: dev first {r['first']:.0f}/43, top3 {r['top3']:.0f}, accepted first {r['acc']:.0f}")
        if best is None or r['first'] > best[1]: best = (beta, r['first'])
    beta = best[0]; P(f"chosen beta = {beta} (ties -> smaller)")
    FH = freq_from(dev)
    P("\n## Held-out (101), run once, history from all 43 development cases")
    P("| Scenario | No history: first / top 3 | With history: first / top 3 | accepted first (no / with) |")
    P("|---|---|---|---|")
    for name, kw in [("Reliable answers, read once", dict()),
                     ("10% reading error, read twice (+third)", dict(err=0.1, verify=True, reps=50)),
                     ("20% reading error, read twice (+third)", dict(err=0.2, verify=True, reps=50))]:
        a = score(held, 0.0, lambda c: None, **dict(kw)); b = score(held, beta, lambda c: FH, **dict(kw))
        P(f"| {name} | {a['first']:.1f} / {a['top3']:.1f} | {b['first']:.1f} / {b['top3']:.1f} | {a['acc']:.1f} / {b['acc']:.1f} |")
    # paired comparison, reliable answers
    g = l = 0; changed = []
    for c in held:
        HIST["beta"] = 0.0; x0 = S.run_case(c, 3, "mix", "det", 0.0, random.Random(0), False)
        HIST["beta"] = beta; HIST["freq"] = FH; x1 = S.run_case(c, 3, "mix", "det", 0.0, random.Random(0), False)
        if x1['first'] and not x0['first']: g += 1; changed.append(("+", c, S.ALL[c]['primary']))
        if x0['first'] and not x1['first']: l += 1; changed.append(("-", c, S.ALL[c]['primary']))
    P(f"\nPaired (reliable answers), history vs no history: gained {g}, lost {l}, exact McNemar p = {mcnemar(g, l):.2g}")
    P(f"changed cases: {changed}")
    json.dump(L, open(OUT + "log.json", "w"), indent=0)
