"""Prusa: zero-check and random-check controls (post hoc; locked design: prior=rank, 3 checks, m5_add=3). No model call."""
import sys, runpy, random, math, json, os
KIT, RES, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
sys.argv = ["checkloop.py", "coverage", "--fmea", "fmea_prusa", "--cases", RES + "/cases.json",
            "--shortlists", RES + "/llm_out/shortlists.json", "--out", OUT]
G = runpy.run_path(KIT + "/checkloop.py")
E, C, HELD, DEV = G["E"], G["C"], G["HELD"], G["DEV"]
run_case, shortlist, prior, pyes_true, update, part_rank = G["run_case"], G["shortlist"], G["prior"], G["pyes_true"], G["update"], G["part_rank"]
PM = json.load(open(RES + "/results/design.json"))["prior"]
def mc(b, c):
    n = b + c; return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
def run_random(c, K, rng):
    truth = C[c]["primary"]; cands = shortlist(c); pm, ev, pmf = prior(c, cands, PM); asked = []
    for _ in range(K):
        el = [s for s, (q, how, _) in E.S.items() if how != "context" and s not in ev and s not in asked and E.question_gain(s, pm) >= 0.05]
        if not el: break
        s = rng.choice(el); asked.append(s); pm = update(pm, s, pyes_true(pmf, truth, s) >= 0.5)
    rk = part_rank(pm); return rk[0] == truth, truth in rk[:3]
L = [f"# Prusa controls (prior={PM}; held {len(HELD)}, dev {len(DEV)})", "", "| Condition | Held first | Held top 3 | Dev first |", "|---|---|---|---|"]
base = {c: (C[c].get("llm_top3") or [])[:1] == [C[c]["primary"]] for c in HELD}
L.append(f"| LLM alone (final top 3) | {sum(base.values())} | {sum(C[c]['primary'] in (C[c].get('llm_top3') or [])[:3] for c in HELD)} | {sum((C[c].get('llm_top3') or [])[:1]==[C[c]['primary']] for c in DEV)} |")
R = {}
for K in range(4):
    R[K] = {c: run_case(c, PM, K=K) for c in HELD + DEV}
    L.append(f"| Loop, {K} information-gain checks | {sum(R[K][c]['first'] for c in HELD)} | {sum(R[K][c]['top3'] for c in HELD)} | {sum(R[K][c]['first'] for c in DEV)} |")
for K in (1, 2, 3):
    f = t = 0
    for rep in range(50):
        rng = random.Random(500 + rep)
        for c in HELD: a, b = run_random(c, K, rng); f += a; t += b
    L.append(f"| Loop, {K} random checks (mean of 50) | {f/50:.1f} | {t/50:.1f} | – |")
L.append("")
z, i3 = R[0], R[3]
for name, A_, B_ in [("3 IG checks vs 0 checks", i3, z)]:
    g = sum(A_[c]["first"] and not B_[c]["first"] for c in HELD); l = sum(B_[c]["first"] and not A_[c]["first"] for c in HELD)
    L.append(f"{name} (held first): gained {g}, lost {l}, p = {mc(g, l):.2g}")
g = sum(z[c]["first"] and not base[c] for c in HELD); l = sum(base[c] and not z[c]["first"] for c in HELD)
L.append(f"0 checks vs LLM alone (held first): gained {g}, lost {l}, p = {mc(g, l):.2g}")
wins = 0
ig3 = sum(i3[c]["first"] for c in HELD)
for rep in range(50):
    rng = random.Random(500 + rep); wins += ig3 > sum(run_random(c, 3, rng)[0] for c in HELD)
L.append(f"IG 3 checks ({ig3}) beat random 3 checks in {wins} of 50 draws")
llm1 = {c: (G["llm"](c))[:1] == [C[c]["primary"]] for c in HELD}
L.append(f"LLM shortlist first-listed part correct (held): {sum(llm1.values())}; equals 0-check result in {sum(llm1[c] == z[c]['first'] for c in HELD)} of {len(HELD)}")
open(OUT + "/RESULTS_prusa_controls.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
