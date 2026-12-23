"""M1 (no documentation) against chance and frequency baselines, exact top-3, Study 1 (58 cases)."""
import os as _os
_ROOT = _os.environ.get("THESIS_ROOT", _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "..")))  # folder that contains "Final Thesis Submission"
import json, csv, collections, math, random
B = _ROOT + "/voron-diagnostic-assistant-public/thesis/"
GT = {r['case_id']: r['gt_primary'] for r in csv.DictReader(open(B + "evaluation/ground_truth.csv"), delimiter=';')}
TYPE = {}
def load(f, arm):
    out = {}
    for l in open(B + "results/" + f):
        x = json.loads(l)
        if x['arm'] == arm: out[x['case']] = x['pred']; TYPE[x['case']] = x['type']
    return out
runs = {"M1 Qwen2.5 7B": load("results_raw.jsonl", "A"), "M1 Llama 3.1 8B": load("results_raw_llama3-1-8b.jsonl", "A"),
        "M1 Mistral 7B": load("results_raw_mistral-7b.jsonl", "A"), "M3 cards, Qwen2.5 7B (reference)": load("results_raw.jsonl", "C")}
cases = sorted(GT); N = len(cases); K = 28
def top3(pred): return sum(GT[c] in (pred.get(c) or [])[:3] for c in cases)
def top1(pred): return sum(GT[c] in (pred.get(c) or [])[:1] for c in cases)
def binom_tail(k, n, p): return sum(math.comb(n, i) * p**i * (1-p)**(n-i) for i in range(k, n+1))
def wilson(k, n, z=1.96):
    p = k/n; d = 1+z*z/n; c = p+z*z/(2*n); h = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n)); return 100*(c-h)/d, 100*(c+h)/d
L = []
P = lambda s: (print(s), L.append(s))
P(f"Study 1 cases: {N}; parts to choose from: {K}; real {sum('Real' in TYPE[c] for c in cases)}, constructed {sum('Constructed' in TYPE[c] for c in cases)}")
p3 = 3/K
P(f"\nChance (3 random parts of {K}): expected exact top-3 = {N*p3:.1f} of {N} ({100*p3:.1f}%); expected exact first = {N/K:.1f}")
# frequency baselines
cnt = collections.Counter(GT[c] for c in cases)
fixed3 = [p for p, _ in cnt.most_common(3)]
ins = sum(GT[c] in fixed3 for c in cases)
loo = 0
for c in cases:
    cc = collections.Counter(GT[d] for d in cases if d != c)
    # deterministic tie-break: alphabetical
    t3 = [p for p, _ in sorted(cc.items(), key=lambda x: (-x[1], x[0]))[:3]]
    loo += GT[c] in t3
P(f"Most common parts in the labels: {cnt.most_common(6)}")
P(f"Frequency baseline, always the 3 most common parts (leave-one-out, fair): {loo} of {N}")
P(f"Frequency baseline, same 3 parts chosen with all labels known (optimistic upper bound): {ins} of {N} ({', '.join(fixed3)})")
P("\n| Configuration | Exact top 3 | 95% CI (%) | p vs chance (one-sided binomial) | Exact first |")
P("|---|---|---|---|---|")
for n, r in runs.items():
    k = top3(r); lo, hi = wilson(k, N)
    P(f"| {n} | {k}/{N} | {lo:.0f}–{hi:.0f} | {binom_tail(k, N, p3):.1e} | {top1(r)}/{N} |")
# real vs constructed for M1 Qwen
r = runs["M1 Qwen2.5 7B"]
for t in ["Real", "Constructed"]:
    cs = [c for c in cases if t in TYPE[c]]
    P(f"M1 Qwen2.5 7B, {t}: exact top 3 {sum(GT[c] in (r.get(c) or [])[:3] for c in cs)}/{len(cs)} (chance {len(cs)*p3:.1f})")
# how often M1 gave fewer than 3 candidates
P(f"M1 Qwen gave fewer than 3 candidates in {sum(len(r.get(c) or [])<3 for c in cases)} of {N} cases")
json.dump(L, open(_ROOT + "/Final Thesis Submission/rework/m1_baselines/m1_baselines_log.json", "w"), indent=0)
