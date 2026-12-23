"""Reproduces every number in FINDINGS_FROM_REVIEW.md that was first computed interactively (traceability).
Run with Python 3 from any folder; paths are absolute to the project. No model is called.
Output: findings_reproduced.md in this folder."""
import os as _os
_ROOT = _os.environ.get("THESIS_ROOT", _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "..")))  # folder that contains "Final Thesis Submission"
import os, sys, json, csv, re, math, glob, random, collections
ROOT = _ROOT + "/"
os.environ["STUB"] = "1"
sys.path.insert(0, ROOT + "voron-diagnostic-assistant-public/thesis/code/src")
from fmea import engine as E, evaluate as EV
ALL = json.load(open(ROOT + "Final Thesis Submission/rework/step1_combining/all_cfg.json"))
SL = json.load(open(ROOT + "Final Thesis Submission/rework/step4_coverage/shortlists.json"))
S = EV.load(); HELD = [(s, c) for s, v in S.items() if s not in ("practice", "test_A") for c in v]
DEV = [(s, c) for s, v in S.items() if s in ("practice", "test_A") for c in v]
L = []
def P(x): print(x); L.append(x)
def mc(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
def covered(text, prim):
    pos = [k for k, v in E.link(text).items() if v > 0]
    return any(E.p_sym(m["id"], k) >= 0.5 for m in E.M if m["part"] == prim for k in pos), len(pos)

# M5 knowledge coverage
for name, cases in [("development", DEV), ("held-out", HELD)]:
    cv = [covered(c[1], c[3]) for _, c in cases]
    P(f"M5 coverage {name}: {sum(x[0] for x in cv)}/{len(cv)}; mean recognised symptoms {sum(x[1] for x in cv)/len(cv):.1f}")
# M7 beyond the pack
t = collections.defaultdict(lambda: [0, 0, 0, 0, 0])
for _, (cid, text, ok, prim) in HELD:
    cv, _ = covered(text, prim); v = t[cv]; m5 = [p[0] if isinstance(p, list) else p for p in ALL[cid]["M5"]]
    v[0] += 1; v[1] += m5[:1] == [prim]; v[2] += ALL[cid]["M7"][:1] == [prim]; v[3] += prim in ALL[cid]["M7"][:3]; v[4] += prim in SL[cid]["init"]
for k in (True, False):
    P(f"M7 beyond pack, pack covers={k}: n={t[k][0]}, M5 first {t[k][1]}, M7 first {t[k][2]}, M7 top3 {t[k][3]}, in M7 initial candidates {t[k][4]}")
# M8 instability (development)
runs = {f.split("/")[-1]: {json.loads(l)["id"]: (json.loads(l).get("ranked_parts") or []) for l in open(f)}
        for f in glob.glob(ROOT + "agent/eval/study_llm/*/eval/reasoner_steps_dev*.jsonl")}
ref = runs["reasoner_steps_dev_s1_rep1.jsonl"]; var = [k for k in runs if "rep" not in k]
hi = [0, 0]; lo = [0, 0]
for c in ref:
    a = sum(runs[k][c][:1] == ref[c][:1] for k in var if ref[c]); g = hi if a >= 3 else lo
    g[0] += 1; g[1] += ref[c][:1] == [ALL[c]["primary"]]
P(f"M8 instability: >=3 of 5 agree {hi[1]}/{hi[0]} correct; <=2 agree {lo[1]}/{lo[0]} correct")
# M9 label transfer
ALLC = [(c, t, p) for s_ in S.values() for c, t, ok_, p in s_]
tok = lambda x: [w for w in re.findall(r"[a-z0-9]+", x.lower()) if len(w) > 2]
DF = collections.Counter(w for _, t_, _ in ALLC for w in set(tok(t_)))
vec = lambda x: {w: n * math.log(1 + len(ALLC) / DF.get(w, 1)) for w, n in collections.Counter(tok(x)).items()}
def cos(a, b):
    n = sum(a[w] * b.get(w, 0) for w in a); d = math.sqrt(sum(v * v for v in a.values()) * sum(v * v for v in b.values())); return n / d if d else 0
M9 = {}
for l in open(ROOT + "agent/eval/study_llm/E_history/eval/reasoner_steps_held_s6_mem3.jsonl"):
    x = json.loads(l); rp = x["ranked_parts"]; M9[x["id"]] = eval(rp) if isinstance(rp, str) else rp
t = collections.defaultdict(lambda: [0, 0, 0]); knn = 0
for _, (c, tx, ok, p) in HELD:
    v = vec(tx); sims = sorted(((cos(v, vec(t2)), c2, p2) for c2, t2, p2 in ALLC if c2 != c), reverse=True)[:3]
    has = p in [x[2] for x in sims]; knn += sims[0][2] == p
    g = t[has]; g[0] += 1; g[1] += ALL[c]["M7"][:1] == [p]; g[2] += M9.get(c, [])[:1] == [p]
P(f"M9: labels contain confirmed: n={t[True][0]} M7 {t[True][1]} -> M9 {t[True][2]}; not: n={t[False][0]} M7 {t[False][1]} -> M9 {t[False][2]}; nearest-case label alone {knn}")
# Strongest baselines vs the check loop
sys.path.insert(0, ROOT + "Final Thesis Submission/rework/step5_checkloop_sim")
import step5 as S5
LP = {c: S5.run_case(c, 3, "mix", "det", 0.0, random.Random(0), verify=False) for c in S5.held}
for key in ["M7", "Q27", "Nem", "Gem"]:
    pr = lambda c: S5.ALL[c]["primary"]
    b = sum(LP[c]["first"] and S5.ALL[c][key][:1] != [pr(c)] for c in S5.held); l = sum((not LP[c]["first"]) and S5.ALL[c][key][:1] == [pr(c)] for c in S5.held)
    P(f"Loop vs {key}: baseline first {sum(S5.ALL[c][key][:1]==[pr(c)] for c in S5.held)}, gained {b}, lost {l}, p = {mc(b, l):.2g}")
# Graph RAG mechanism (Study 1) and real-report counts
B = ROOT + "voron-diagnostic-assistant-public/thesis/"
GT = {r["case_id"]: r["gt_primary"] for r in csv.DictReader(open(B + "evaluation/ground_truth.csv"), delimiter=";")}
X = {}
for l in open(ROOT + "agent/eval/results_raw.jsonl"):
    x = json.loads(l); X[(x["arm"], x["case"])] = x
gains = [c for c in GT if GT[c] in X[("G", c)]["pred"][:3] and GT[c] not in X[("C", c)]["pred"][:3]]
losses = [c for c in GT if GT[c] not in X[("G", c)]["pred"][:3] and GT[c] in X[("C", c)]["pred"][:3]]
real = [c for c in GT if c.startswith("R")]; later = [c for c in real if int(c[1:]) > 14]
P(f"G vs cards (top 3): gains {gains}, losses {losses}")
for a in "ACG": P(f"arm {a}: top3 all {sum(GT[c] in X[(a,c)]['pred'][:3] for c in GT)}/58, real {sum(GT[c] in X[(a,c)]['pred'][:3] for c in real)}/30, later real {sum(GT[c] in X[(a,c)]['pred'][:3] for c in later)}/16")

# M5 coverage by fault type (Chapter 6.2)
for name, cases in [("development", DEV), ("held-out", HELD)]:
    cfg = [c for _, c in cases if c[3] in ("firmware_config_macros", "slicer_settings")]; hw = [c for _, c in cases if c[3] not in ("firmware_config_macros", "slicer_settings")]
    P(f"M5 coverage {name}: config/slicer {sum(covered(c[1], c[3])[0] for c in cfg)}/{len(cfg)}, hardware {sum(covered(c[1], c[3])[0] for c in hw)}/{len(hw)}")
hi = [c for _, c in HELD if covered(c[1], c[3])[1] >= 3]
P(f"M5 held-out with >=3 recognised symptoms: first {sum([p[0] if isinstance(p, list) else p for p in ALL[c[0]]['M5']][:1] == [c[3]] for c in hi)} of {len(hi)}")

# Chapter 6 revision (supervisor review 4)
m5f = lambda c: [p[0] if isinstance(p, list) else p for p in ALL[c]["M5"]]
for name, sets in [("test_B", ["test_B"]), ("new 71", ["test_C", "test_D", "test_E", "test_F", "test_G", "test_H"])]:
    cs = [c for s_ in sets for c in S[s_]]
    P(f"M5 coverage {name}: {sum(covered(c[1], c[3])[0] for c in cs)}/{len(cs)}; M5 first {sum(m5f(c[0])[:1] == [c[3]] for c in cs)}")
lo = [c for _, c in HELD if covered(c[1], c[3])[1] < 3]
P(f"M5 held-out with <3 recognised symptoms: first {sum(m5f(c[0])[:1] == [c[3]] for c in lo)} of {len(lo)}")
for key in ["Gem", "Nem", "Q27", "M7"]:
    b = sum(ALL[c[0]][key][:1] == [c[3]] and m5f(c[0])[:1] != [c[3]] for _, c in HELD); l = sum(ALL[c[0]][key][:1] != [c[3]] and m5f(c[0])[:1] == [c[3]] for _, c in HELD)
    P(f"{key} vs M5 first: {b}/{l}, p = {mc(b, l):.3g}")
Q32 = {r["id"]: r["R_top3"].split() for r in csv.DictReader(open(ROOT + "agent/eval/reasoner_held_32b.csv"))}
Q0 = {r["id"]: r["R_top3"].split() for r in csv.DictReader(open(ROOT + "agent/eval/reasoner_held_nopack.csv"))}
pr = lambda c: ALL[c]["primary"]
P(f"Qwen2.5 32B top 3: with pack {sum(pr(c) in Q32[c] for c in Q32)}, without {sum(pr(c) in Q0[c] for c in Q0)}; "
  f"{sum(pr(c) in Q32[c] and pr(c) not in Q0[c] for c in Q32)}/{sum(pr(c) not in Q32[c] and pr(c) in Q0[c] for c in Q32)}")

open(os.path.dirname(os.path.abspath(__file__)) + "/findings_reproduced.md", "w").write("\n".join(L) + "\n")
