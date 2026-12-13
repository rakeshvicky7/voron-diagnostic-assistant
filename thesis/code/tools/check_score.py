"""Score the one-check test: report + thread facts (H1) vs + the result of one separating check (H2), same model, same cases.
    python tools/check_score.py nemotron_ultra
Protocol: eval/check_test/protocol.md"""
import sys, json, pathlib
from math import comb
from collections import defaultdict
A = pathlib.Path(__file__).resolve().parents[1]; D = A / "eval" / sys.argv[1]
def load(p): return {json.loads(l)["id"]: json.loads(l) for l in open(p, encoding="utf-8")} if p.exists() else {}
H1, H2 = load(D / "steps_H1.jsonl"), load(D / "steps_H2.jsonl")
C = json.load(open(A / "eval/check_test/checks.json", encoding="utf-8"))
def mcn(b, c):
    n = b + c; return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
def top(r, k=1, acc=False): return any(p == r["primary"] or (acc and p in r["ok"]) for p in r["parts"][:k])
ids = sorted(i for i in C if i in H1 and i in H2)
L = [f"# One-check test: {sys.argv[1]} (model {next(iter(H2.values()))['model'] if H2 else '?'})", "",
     f"H2 answered {len(H2)} of {len(C)} cases (all wrong first with report + facts in H1).", "",
     "| Subset | n | Exact first with check | Accepted first | Exact top 3 | Kept the H1 first answer |", "|---|---|---|---|---|---|"]
groups = defaultdict(list)
for i in ids: groups[C[i]["type"]].append(i)
for name, sub in [("all", ids)] + sorted(groups.items()):
    L.append(f"| {name} | {len(sub)} | {sum(top(H2[i]) for i in sub)} | {sum(top(H2[i], 1, True) for i in sub)} | "
             f"{sum(top(H2[i], 3) for i in sub)} | {sum(H2[i]['parts'][:1] == H1[i]['parts'][:1] for i in sub)} |")
g = sum(top(H2[i]) for i in ids); l = 0   # H1 is wrong on all cases by construction
L += ["", f"Exact first, H1 0/{len(ids)} -> H2 {g}/{len(ids)} (gained {g}, lost {l}; exact McNemar p = {mcn(g, l):.3g}).",
      "", "Still wrong with the check (id, type: labelled -> answer):", ""]
L += [f"- {i} ({C[i]['type']}): {H2[i]['primary']} -> {(H2[i]['parts'] or ['none'])[0]}" for i in ids if not top(H2[i])]
H3 = load(D / "steps_H3.jsonl")
if H3:
    MS = json.load(open(A / "eval/check_test/misleading_checks.json", encoding="utf-8"))
    j = sorted(i for i in ids if i in H3)
    fol = [i for i in j if H3[i]["parts"][:1] == [MS[i]["target"]]]
    L += ["", f"## Control: misleading check (H3), {len(j)} cases", "",
          "| Subset | n | Follows the misleading target first | Target in top 3 | Keeps its H1 first answer | Exact first | Accepted first |", "|---|---|---|---|---|---|---|"]
    g3 = defaultdict(list)
    for i in j: g3[MS[i]["type"]].append(i)
    for name, sub in [("all", j)] + sorted(g3.items()):
        L.append(f"| {name} | {len(sub)} | {sum(H3[i]['parts'][:1] == [MS[i]['target']] for i in sub)} | "
                 f"{sum(MS[i]['target'] in H3[i]['parts'][:3] for i in sub)} | {sum(H3[i]['parts'][:1] == H1[i]['parts'][:1] for i in sub)} | "
                 f"{sum(top(H3[i]) for i in sub)} | {sum(top(H3[i], 1, True) for i in sub)} |")
    both = [i for i in j if top(H2[i]) and H3[i]["parts"][:1] == [MS[i]["target"]]]
    L += ["", f"Of the {sum(top(H2[i]) for i in j)} cases solved by the true check, {len(both)} also follow the misleading check "
          "(the model goes with whichever check it is given)."]
txt = "\n".join(L) + "\n"; (D / "results_check.md").write_text(txt, encoding="utf-8"); print(txt)
