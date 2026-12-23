"""Step 2 (exploratory, offline): can the failure model choose a discriminating check WITHOUT knowing the cause?
Cases: Nemotron's 43 remaining misses (detailed report). Candidates come from Nemotron (and optionally M5).
The failure model picks the check (symptom question) with the highest information gain per effort among the
candidates. The answer is simulated from the CONFIRMED part's failure modes (the expected result under the
confirmed fault, as in the thesis targeted-check experiment). The ranking is then updated with the failure
model's own likelihoods. This is an idealised estimate: it assumes the failure model's symptom links are right
and that the evidence is interpreted correctly."""
import os as _os
_ROOT = _os.environ.get("THESIS_ROOT", _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "..")))  # folder that contains "Final Thesis Submission"
import os, sys, json, csv
os.environ.setdefault("STUB", "1")
REPO = _ROOT + "/voron-diagnostic-assistant-public/thesis"
sys.path.insert(0, REPO + "/code/src")
from fmea import engine as E

FACTS = json.load(open(_ROOT + "/agent/eval/thread_facts/all_facts.json"))
CHK = json.load(open(REPO + "/results/check_test/checks.json"))
H1 = {r['id']: r for r in csv.DictReader(open(REPO + "/results/nemotron_ultra/results_H1.csv"))}
ALL = json.load(open("/tmp/m5_all.json"))

def facts_text(c):
    f = FACTS[c]['facts']
    if isinstance(f, list):
        f = " ".join(x if isinstance(x, str) else x.get('fact', str(x)) for x in f)
    return f

def detailed(c): return ALL[c]['text'] + "\nLater observations: " + facts_text(c)

def nem_top3(c):
    r = H1[c]; t = r['top3'].split() if r['top3'] else []
    if r['top1'] and (not t or t[0] != r['top1']): t = [r['top1']] + [x for x in t if x != r['top1']]
    return t[:3]

RANKW = [0.5, 0.3, 0.2]

def prior_modes(text, cands, rankw):
    ev = E.link(text); pm, pp = E.posterior(ev, named=E.mentions(text))
    out = {}
    for i, p in enumerate(cands):
        ms = {m: v for m, v in pm.items() if E.MODES[m]['part'] == p}
        if not ms or sum(ms.values()) == 0: ms = {m: 1.0 for m in E.MODES if E.MODES[m]['part'] == p}
        z = sum(ms.values()) or 1
        for m, v in ms.items(): out[m] = rankw[i] * v / z
    z = sum(out.values()); return {m: v / z for m, v in out.items()}, ev, pm

def part_dist(pm):
    d = {}
    for m, v in pm.items(): d[E.MODES[m]['part']] = d.get(E.MODES[m]['part'], 0) + v
    return dict(sorted(d.items(), key=lambda x: -x[1]))

def true_pyes(pm_full, truth, sid):
    ms = {m: v for m, v in pm_full.items() if E.MODES[m]['part'] == truth}
    if not ms or sum(ms.values()) == 0: ms = {m: 1.0 for m in E.MODES if E.MODES[m]['part'] == truth}
    z = sum(ms.values()); return sum(v / z * E.p_sym(m, sid) for m, v in ms.items())

def choose(pm, ev, asked):
    best = None
    for sid, (q, how, _) in E.S.items():
        if how == "context" or sid in ev or sid in asked: continue
        g = E.question_gain(sid, pm)
        if g < 0.05: continue
        sc = g / E.COST.get(how, 1.0)
        if best is None or sc > best[0]: best = (sc, g, sid, how, q)
    return best

def update(pm, sid, yes):
    a = E.YES_CONF if yes else E.NO_CONF
    out = {}
    for m, v in pm.items():
        p = E.p_sym(m, sid); like = p if yes else 1 - p
        out[m] = v * (a * like + (1 - a) * 0.5)
    z = sum(out.values()); return {m: v / z for m, v in out.items()}

def run(cands_fn, K=3, flip_first=False):
    res = []
    for c in CHK:
        truth = ALL[c]['primary']; text = detailed(c); cands = cands_fn(c, text)
        rw = (RANKW + [0.1] * 10)[:len(cands)]
        pm, ev, pmfull = prior_modes(text, cands, rw); asked = []; firsts = []; qs = []
        for k in range(K):
            ch = choose(pm, ev, asked)
            if not ch: break
            _, g, sid, how, q = ch; asked.append(sid); qs.append((how, q, round(g, 3)))
            yes = true_pyes(pmfull, truth, sid) >= 0.5
            if flip_first and k == 0: yes = not yes
            pm = update(pm, sid, yes); firsts.append(next(iter(part_dist(pm))))
        res.append(dict(id=c, truth=truth, ok=ALL[c]['ok'], cands=cands, incands=truth in cands,
                        asked=asked, questions=qs, firsts=firsts, nem_first=cands[0] if cands else None))
    return res

def after(r, k):
    if not r['firsts']: return r['nem_first']
    return r['firsts'][min(k, len(r['firsts'])) - 1]

def summary(name, res, K=3):
    n = len(res); cov = sum(r['incands'] for r in res)
    row = [name, f"{cov}/{n}"]
    for k in range(1, K + 1):
        row.append(sum(after(r, k) == r['truth'] for r in res))
    row.append(sum(1 for r in res if not r['firsts']))
    return row

if __name__ == "__main__":
    A = lambda c, t: nem_top3(c)
    def B(c, t):
        m5 = [p for p, _ in E.rank_text(t, 3)]
        return list(dict.fromkeys(nem_top3(c) + m5))
    out = {}
    print("| Candidate set | Truth in candidates | Right first after 1 check | after 2 | after 3 | no check found |")
    for nm, fn in [("A: Nemotron top 3", A), ("B: Nemotron top 3 + M5 top 3", B)]:
        r = run(fn); out[nm] = r; print("|", " | ".join(map(str, summary(nm, r))), "|")
        rf = run(fn, flip_first=True); out[nm + " (first answer flipped)"] = rf
        print("|", " | ".join(map(str, summary(nm + " (first answer FLIPPED = misleading)", rf))), "|")
    json.dump(out, open("/tmp/step2_res.json", "w"), indent=1)
