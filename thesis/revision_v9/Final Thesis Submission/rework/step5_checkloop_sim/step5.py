"""Step 5 (offline, simulated technician = arm B): the full check loop on Qwen shortlists.
Input: the owner's FIRST report only (all 144 cases; dev 43 / held-out 101, split as in step 1).
Shortlist: Qwen3.5 27B initial candidates (M7 analyse step) + failure-model (M5) top 3   [chosen on dev in step 4].
Loop: the failure model picks up to 3 checks by information gain per effort, WITHOUT the label.
Answers: what the confirmed fault would show, simulated from the failure model:
   'det'   : yes if P(symptom | confirmed part) >= 0.5  (reliable technician, as in steps 2-3)
   'samp'  : yes with probability P(symptom | confirmed part)  (fault does not always show the symptom)
   noise e : each reading wrong with probability e (technician error)
Verification: each check read twice; if the two readings disagree a third reading decides (step 3: redundancy).
Final ranking: failure-model posterior restricted to the shortlist. Score: confirmed part first / in top 3.
Prior weighting and the stopping rule are chosen on development only, then applied once to held-out.
CAVEAT: the same failure model chooses checks, simulates answers and interprets them -> optimistic (upper bound)."""
import os as _os
_ROOT = _os.environ.get("THESIS_ROOT", _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "..")))  # folder that contains "Final Thesis Submission"
import os, sys, json, random
os.environ.setdefault("STUB", "1")
REPO = _ROOT + "/voron-diagnostic-assistant-public/thesis"
sys.path.insert(0, REPO + "/code/src")
from fmea import engine as E
OUT = _ROOT + "/Final Thesis Submission/rework/step5_checkloop_sim/"
SL = json.load(open(_ROOT + "/Final Thesis Submission/rework/step4_coverage/shortlists.json"))
ALL = json.load(open(_ROOT + "/Final Thesis Submission/rework/step1_combining/all_cfg.json"))
held = [c for c, d in ALL.items() if d['set'].startswith('test_') and d['set'] != 'test_A']
dev = [c for c in ALL if c not in held]

def shortlist(c):
    s = SL[c]; return list(dict.fromkeys(s['init'] + s['M5'][:3]))

def part_dist(pm):
    d = {}
    for m, v in pm.items(): d[E.MODES[m]['part']] = d.get(E.MODES[m]['part'], 0) + v
    return [p for p, _ in sorted(d.items(), key=lambda x: -x[1])]

def prior(c, cands, mode):
    text = ALL[c]['text']; ev = E.link(text); pm, _ = E.posterior(ev, named=E.mentions(text))
    qrank = SL[c]['init']
    out = {}
    for p in cands:
        ms = {m: v for m, v in pm.items() if E.MODES[m]['part'] == p}
        if not ms or sum(ms.values()) == 0: ms = {m: 1e-6 for m in E.MODES if E.MODES[m]['part'] == p}
        tot = sum(ms.values())
        if mode == "m5":            # failure-model posterior only
            w = tot
        elif mode == "rank":        # Qwen order first, then M5 additions
            i = cands.index(p); w = 1.0 / (i + 1)
        else:                       # "mix": half M5 posterior share, half Qwen rank share
            w = None
        for m, v in ms.items(): out[m] = (w if w is not None else 1.0) * v / tot
        if mode == "mix":
            for m in ms: out[m] = (ms[m] / tot) * (0.5 * tot + 0.5 * (1.0 / ((qrank.index(p) + 1) if p in qrank else 4)))
    z = sum(out.values()); return {m: v / z for m, v in out.items()}, ev, pm

def pyes_true(pmfull, truth, sid):
    ms = {m: v for m, v in pmfull.items() if E.MODES[m]['part'] == truth}
    if not ms or sum(ms.values()) == 0: ms = {m: 1.0 for m in E.MODES if E.MODES[m]['part'] == truth}
    z = sum(ms.values()); return sum(v / z * E.p_sym(m, sid) for m, v in ms.items())

def choose(pm, ev, asked):
    best = None
    for sid, (q, how, _) in E.S.items():
        if how == "context" or sid in ev or sid in asked: continue
        g = E.question_gain(sid, pm)
        if g < 0.05: continue
        sc = g / E.COST.get(how, 1.0)
        if best is None or sc > best[0]: best = (sc, sid)
    return None if best is None else best[1]

def update(pm, sid, yes):
    a = E.YES_CONF if yes else E.NO_CONF
    out = {m: v * (a * (E.p_sym(m, sid) if yes else 1 - E.p_sym(m, sid)) + (1 - a) * 0.5) for m, v in pm.items()}
    z = sum(out.values()); return {m: v / z for m, v in out.items()}

def run_case(c, K, pmode, amode, err, rng, verify=True, stop=None):
    truth = ALL[c]['primary']; cands = shortlist(c)
    pm, ev, pmfull = prior(c, cands, pmode); asked = []; reads = 0
    for _ in range(K):
        if stop is not None:
            d = {}
            for m, v in pm.items(): d[E.MODES[m]['part']] = d.get(E.MODES[m]['part'], 0) + v
            if max(d.values()) >= stop: break
        sid = choose(pm, ev, asked)
        if sid is None: break
        asked.append(sid)
        py = pyes_true(pmfull, truth, sid)
        real = (py >= 0.5) if amode == "det" else (rng.random() < py)   # what the machine shows
        def read():
            nonlocal reads; reads += 1
            return (not real) if rng.random() < err else real
        a1 = read()
        if verify:
            a2 = read()
            if a1 != a2: a1 = read()                                         # third reading decides
        pm = update(pm, sid, a1)
    rk = part_dist(pm)
    return dict(first=rk[0] == truth, top3=truth in rk[:3], acc=rk[0] in ALL[c]['ok'], checks=len(asked), reads=reads)

def evaluate(cases, K=3, pmode="m5", amode="det", err=0.0, verify=True, stop=None, reps=1):
    tot = dict(first=0, top3=0, acc=0, checks=0, reads=0)
    for r in range(reps):
        rng = random.Random(1000 + r)
        for c in cases:
            x = run_case(c, K, pmode, amode, err, rng, verify, stop)
            for k in tot: tot[k] += x[k]
    return {k: v / reps for k, v in tot.items()}

def base(cases):  # before any check: Qwen M7 final ranking (thesis) and failure-model ranking of shortlist
    f = sum(ALL[c]['M7'][:1] == [ALL[c]['primary']] for c in cases)
    t = sum(ALL[c]['primary'] in ALL[c]['M7'][:3] for c in cases)
    return f, t

if __name__ == "__main__":
    L = []
    P = lambda *a: (print(*a), L.append(" ".join(map(str, a))))
    n_d, n_h = len(dev), len(held)
    P(f"Baseline M7 (Qwen3.5 27B, 3 steps, no checks): dev first {base(dev)[0]}/{n_d} top3 {base(dev)[1]}; held first {base(held)[0]}/{n_h} top3 {base(held)[1]}")
    P("\n## A. Design choices on DEVELOPMENT only (det answers, no error, 3 checks)")
    for pmode in ["m5", "rank", "mix"]:
        for K in [0, 1, 2, 3]:
            r = evaluate(dev, K=K, pmode=pmode)
            P(f"prior={pmode:4s} checks={K}: first {r['first']:.0f}/{n_d}  top3 {r['top3']:.0f}  accepted-first {r['acc']:.0f}")
    for stop in [None, 0.8, 0.9]:
        r = evaluate(dev, K=3, pmode="m5", stop=stop)
        P(f"stop at leader>= {stop}: first {r['first']:.0f}/{n_d}  checks/case {r['checks']/n_d:.2f}")
    json.dump(L, open(OUT + "dev_log.json", "w"), indent=0)
