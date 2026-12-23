"""Step 7: the check loop with answers taken from the real thread record (see PROTOCOL.md, written before the run)."""
import os as _os
_ROOT = _os.environ.get("THESIS_ROOT", _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "..")))  # folder that contains "Final Thesis Submission"
import sys, json, random, math, collections
sys.path.insert(0, _ROOT + "/Final Thesis Submission/rework/step5_checkloop_sim")
import step5 as S
E = S.E
OUT = _ROOT + "/Final Thesis Submission/rework/step7_real_answers/"
F = json.load(open(_ROOT + "/agent/eval/thread_facts/all_facts.json"))
cases = [c for c in S.held if c in F and F[c].get("facts")]

def record(c):
    f = F[c]["facts"]
    return " ".join(x if isinstance(x, str) else x.get("fact", "") for x in f)

REC = {c: {k: v for k, v in E.link(record(c)).items()} for c in cases}     # label-blind reading of the record

def real_answer(c, sid):
    v = REC[c].get(sid)
    if v is None: return None
    return v > 0

def run_real(c, rule):
    truth = S.ALL[c]["primary"]; cands = S.shortlist(c)
    pm, ev, _ = S.prior(c, cands, "mix"); asked = []; answered = 0
    limit_asked = 3 if rule == "R1" else 6
    while len(asked) < limit_asked and answered < 3:
        sid = S.choose(pm, ev, asked)
        if sid is None: break
        asked.append(sid); a = real_answer(c, sid)
        if a is None: continue
        answered += 1; pm = S.update(pm, sid, a)
    rk = S.part_dist(pm)
    return dict(first=rk[0] == truth, top3=truth in rk[:3], acc=rk[0] in S.ALL[c]["ok"], asked=len(asked), answered=answered)

def run_passive(c):
    truth = S.ALL[c]["primary"]; cands = S.shortlist(c)
    pm, ev, _ = S.prior(c, cands, "mix")
    for sid, v in REC[c].items():
        if sid in ev: continue
        pm = S.update(pm, sid, v > 0)
    rk = S.part_dist(pm)
    return dict(first=rk[0] == truth, top3=truth in rk[:3], acc=rk[0] in S.ALL[c]["ok"])

def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)

base = {c: dict(first=S.ALL[c]["M7"][:1] == [S.ALL[c]["primary"]], top3=S.ALL[c]["primary"] in S.ALL[c]["M7"][:3],
                acc=bool(S.ALL[c]["M7"]) and S.ALL[c]["M7"][0] in S.ALL[c]["ok"]) for c in cases}
sim = {c: S.run_case(c, 3, "mix", "det", 0.0, random.Random(0), verify=False) for c in cases}
R1 = {c: run_real(c, "R1") for c in cases}
R2 = {c: run_real(c, "R2") for c in cases}
C1 = {c: run_passive(c) for c in cases}
n = len(cases)
L = [f"# Step 7 – check loop with answers from the real thread record ({n} held-out cases with thread facts)", "",
     "| Condition | Exact first | Top 3 | Accepted first | Checks asked / answered per case | vs M7 first (gained/lost, p) |", "|---|---|---|---|---|---|"]
for name, R, extra in [("M7 first report only (Qwen3.5 27B)", base, ""), ("Loop, simulated answers (step 5)", sim, ""),
                       ("Loop R1, real-record answers (primary)", R1, "R"), ("Loop R2, real-record answers, up to 6 asked", R2, "R"),
                       ("Control C1, all record symptoms, no check selection", C1, "")]:
    f = sum(R[c]["first"] for c in cases); t = sum(R[c]["top3"] for c in cases); a = sum(R[c]["acc"] for c in cases)
    qa = f"{sum(R[c]['asked'] for c in cases)/n:.1f} / {sum(R[c]['answered'] for c in cases)/n:.1f}" if extra else "–"
    if R is base: cmp = "–"
    else:
        g = sum(R[c]["first"] and not base[c]["first"] for c in cases); l = sum(base[c]["first"] and not R[c]["first"] for c in cases)
        cmp = f"{g}/{l}, p = {mcnemar(g, l):.3g}"
    L.append(f"| {name} | {f} | {t} | {a} | {qa} | {cmp} |")
ans = collections.Counter(min(R1[c]["answered"], 3) for c in cases)
L += ["", f"R1: cases by number of answered checks: {dict(sorted(ans.items()))}",
      f"Symptoms recognised in the record per case: mean {sum(len(REC[c]) for c in cases)/n:.1f}"]
# R1 vs C1, R1 vs simulated
g = sum(R1[c]["first"] and not C1[c]["first"] for c in cases); l = sum(C1[c]["first"] and not R1[c]["first"] for c in cases)
L.append(f"R1 vs C1 (exact first): {g}/{l}, p = {mcnemar(g, l):.3g}")
# answer agreement real vs simulated for the checks R1 asked
agree = dis = unk = 0
for c in cases:
    truth = S.ALL[c]["primary"]; cands = S.shortlist(c); pm, ev, pmf = S.prior(c, cands, "mix"); asked = []
    for _ in range(3):
        sid = S.choose(pm, ev, asked)
        if sid is None: break
        asked.append(sid); r = real_answer(c, sid); s_ = S.pyes_true(pmf, truth, sid) >= 0.5
        if r is None: unk += 1
        elif r == s_: agree += 1
        else: dis += 1
        if r is not None: pm = S.update(pm, sid, r)
L.append(f"First three checks of R1: real answer unknown {unk}, agrees with the simulated answer {agree}, disagrees {dis}")
open(OUT + "RESULTS_step7.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
