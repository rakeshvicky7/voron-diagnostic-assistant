"""Score Gemini API runs (eval/<folder>/steps_G1.jsonl, steps_G3.jsonl) against Qwen F1/F3/F5 and the cause coding.
    python tools/gemini_api_score.py gemini_lite"""
import os, sys, json, csv, math, collections, pathlib
os.environ.setdefault("STUB", "1")
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "tools")); sys.path.insert(0, str(A / "src"))
import counterfactual as CF
D = A / "eval" / sys.argv[1]; C = A / "eval" / "counterfactual"
def load(p): 
    out = {}
    if p.exists():
        for l in open(p, encoding="utf-8"): x = json.loads(l); out[x["id"]] = x
    return out
G1, G3 = load(D / "steps_G1.jsonl"), load(D / "steps_G3.jsonl")
F = {r: load(C / f"steps_{r}.jsonl") for r in ("F1", "F3", "F5", "F6")}
first = lambda x: x["parts"][0] if x and x["parts"] else None
def mcn(b, c):
    n = b + c; return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
DEV = {"practice", "test_A"}
model = next(iter(G1.values()), next(iter(G3.values()), {})).get("model", "?")
L = [f"# Gemini API run: {sys.argv[1]} (model {model})", ""]
missing = [i for i in F["F1"] if i not in G1]
L.append(f"G1 answered {len(G1)} of 144 (missing: {' '.join(missing) or 'none'}); G3 answered {len(G3)} of 21; "
         f"G1 answers without a valid part: {sum(not x['parts'] for x in G1.values())}.")
L += ["", "| Set | n | Gemini exact first | Qwen3.5 27B (F1) exact first | Gemini accepted first | F1 accepted first | Gemini exact top 3 | F1 exact top 3 | Qwen3.5 9B (F5) exact first |", "|---|---|---|---|---|---|---|---|---|"]
def row(lab, ids):
    ids = [i for i in ids if i in G1]
    ex = lambda x, i: first(x) == x["primary"]; ac = lambda x, i: first(x) in x["ok"]; t3 = lambda x, i: x["primary"] in x["parts"][:3]
    s = lambda R, f: sum(f(R[i], i) for i in ids if i in R)
    L.append(f"| {lab} | {len(ids)} | {s(G1, ex)} | {s(F['F1'], ex)} | {s(G1, ac)} | {s(F['F1'], ac)} | {s(G1, t3)} | {s(F['F1'], t3)} | {s(F['F5'], ex)} |")
allid = list(G1)
row("all", allid); row("held-out", [i for i in allid if G1[i]["set"] not in DEV])
row("new 71", [i for i in allid if G1[i]["set"] not in DEV | {"test_B"}]); row("test_H", [i for i in allid if G1[i]["set"] == "test_H"])
row("development", [i for i in allid if G1[i]["set"] in DEV])
L.append("")
for nm, f in (("exact", lambda x: first(x) == x["primary"]), ("accepted", lambda x: first(x) in x["ok"])):
    ids = [i for i in G1 if i in F["F1"]]
    b = sum(f(G1[i]) and not f(F["F1"][i]) for i in ids); c = sum(f(F["F1"][i]) and not f(G1[i]) for i in ids)
    L.append(f"- Paired with F1, {nm} first (n={len(ids)}): Gemini only {b}, Qwen only {c}, exact McNemar p = {mcn(b, c):.3f}")
# cause coding
ev = {r["id"]: r["evidence_status"] for r in csv.DictReader(open(A / "eval/cause_coding/case_evidence_coding.csv"))}
held_miss = {r["id"]: r["cause_final"] for r in csv.DictReader(open(A / "eval/cause_coding/coded_misses_final.csv")) if r["run"] == "R_held_27B_pack"}
L += ["", "## Cases on which Qwen3.5 27B (three steps, held-out) failed, by coded cause: does Gemini get them right first?", "",
      "| Coded cause of the Qwen miss | n (answered by Gemini) | Gemini exact first | Gemini accepted first |", "|---|---|---|---|"]
for cause in ("missing_info", "reasoning", "critique", "extraction", "label", "knowledge", "no_output"):
    ids = [i for i, c in held_miss.items() if c == cause and i in G1]
    if ids: L.append(f"| {cause} | {len(ids)} | {sum(first(G1[i]) == G1[i]['primary'] for i in ids)} | {sum(first(G1[i]) in G1[i]['ok'] for i in ids)} |")
# also F1-misses coded by case evidence
f1miss = [i for i in G1 if i in F["F1"] and first(F["F1"][i]) != F["F1"][i]["primary"]]
byev = collections.defaultdict(list)
for i in f1miss: byev[ev.get(i, "not coded")].append(i)
L += ["", "Qwen F1 (single call) misses by case evidence status, and how many Gemini gets right first (exact):", ""]
for k, ids in sorted(byev.items()): L.append(f"- {k}: {len(ids)} F1 misses; Gemini exact first on {sum(first(G1[i]) == G1[i]['primary'] for i in ids)}")
# counterfactual
AFF = {"R06": 1, "C02": 1, "H03": 1, "H09": 1, "C03": 2, "H61": 2, "R17": 2, "H20": 2, "C06": 3, "C07": 3, "C05": 4, "H04": 4,
       "C01": 5, "C15": 5, "H31": 5, "C27": 6, "R15": 6, "P01": 7, "C12": 7, "R22": 7, "H18": 7}
DOC = {n: c for n, imm, c, *_ in CF.MODS}; HAB = {n: imm for n, imm, *_ in CF.MODS}
if G3:
    ids = [i for i in AFF if i in G3]
    d1 = sum(first(G3[i]) == DOC[AFF[i]] for i in ids); d3 = sum(DOC[AFF[i]] in G3[i]["parts"][:3] for i in ids); h1 = sum(first(G3[i]) == HAB[AFF[i]] for i in ids)
    base = [i for i in AFF if i in G1]; bd = sum(first(G1[i]) == DOC[AFF[i]] for i in base); bh = sum(first(G1[i]) == HAB[AFF[i]] for i in base)
    sw = sum(first(G3[i]) == DOC[AFF[i]] and first(G1[i]) != DOC[AFF[i]] for i in ids if i in G1); aw = sum(first(G3[i]) != DOC[AFF[i]] and first(G1[i]) == DOC[AFF[i]] for i in ids if i in G1)
    L += ["", "## Modified documentation (21 affected cases)", "",
          f"- Gemini, modified: documented cause first {d1}/{len(ids)}, in top 3 {d3}, usual cause first {h1}, other {len(ids) - d1 - h1}",
          f"- Gemini, normal documentation (baseline): documented cause first {bd}/{len(base)}, usual cause first {bh}",
          f"- Switched to the documented cause {sw}, away {aw}; McNemar p = {mcn(sw, aw):.3f}",
          f"- For comparison, Qwen3.5 27B single call: documented first 13/21 (F3), 9B 13/21 (F6)"]
    L += ["", "| Case | Mod | Doc cause | Gemini normal | Gemini modified | Qwen F3 |", "|---|---|---|---|---|---|"]
    for i in ids:
        tag = lambda p: "**doc**" if p == DOC[AFF[i]] else ("habit" if p == HAB[AFF[i]] else str(p))
        L.append(f"| {i} | {AFF[i]} | {DOC[AFF[i]]} | {tag(first(G1.get(i)))} | {tag(first(G3[i]))} | {tag(first(F['F3'].get(i)))} |")
txt = "\n".join(L) + "\n"
if "gemini" not in model.lower(): txt = txt.replace("Gemini API run", "Large-model run").replace("Gemini", "Large model")
(D / "results.md").write_text(txt, encoding="utf-8"); print(txt)
