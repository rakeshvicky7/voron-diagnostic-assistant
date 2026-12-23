import sys, runpy, random, json
KIT, RES, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, KIT)
sys.argv = ["checkloop.py", "coverage", "--fmea", "fmea_prusa", "--cases", RES + "/cases.json", "--shortlists", RES + "/llm_out/shortlists.json", "--out", OUT]
G = runpy.run_path(KIT + "/checkloop.py")
E, C, HELD = G["E"], G["C"], G["HELD"]
shortlist, prior, pyes_true, update, part_rank, run_case = G["shortlist"], G["prior"], G["pyes_true"], G["update"], G["part_rank"], G["run_case"]
PM = "rank"
def run_random(c, K, rng):
    truth = C[c]["primary"]; pm, ev, pmf = prior(c, shortlist(c), PM); asked = []
    for _ in range(K):
        el = [s for s, (q, how, _) in E.S.items() if how != "context" and s not in ev and s not in asked and E.question_gain(s, pm) >= 0.05]
        if not el: break
        s = rng.choice(el); asked.append(s); pm = update(pm, s, pyes_true(pmf, truth, s) >= 0.5)
    return part_rank(pm)[0] == truth
ig = {c: run_case(c, PM, K=3)["first"] for c in HELD}; rnd = {c: 0.0 for c in HELD}
for rep in range(50):
    rng = random.Random(500 + rep)
    for c in HELD: rnd[c] += run_random(c, 3, rng) / 50
d = [ig[c] - rnd[c] for c in HELD]; b = random.Random(1)
bs = sorted(sum(d[b.randrange(len(d))] for _ in d) for _ in range(10000))
s = f"Prusa: IG {sum(ig.values())}, random mean {sum(rnd.values()):.1f}, difference {sum(d):.1f}; 95% bootstrap {bs[249]:.1f} to {bs[9749]:.1f}"
print(s); open(OUT + "/RESULTS_prusa_bootstrap.md", "w").write(s + "\n")
