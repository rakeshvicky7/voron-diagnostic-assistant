"""Re-computes the main numbers of the thesis from the stored model outputs and prints PASS/FAIL.
No model is run; CPU only; needs Python 3.10+ and openpyxl.
    python reproduce_all.py          (run inside the thesis/ folder)
Each line names the thesis table or section it checks."""
import csv, json, math, os, re, sys, collections
from math import comb
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "results"); V = os.path.join(H, "evaluation")
sys.path.insert(0, os.path.join(R, "case_level"))
P = lambda *a: os.path.join(R, *a)
ok_all = True
def check(name, got, want):
    global ok_all
    good = got == want; ok_all &= good
    print(f"{'PASS' if good else 'FAIL'}  {name}: {got}" + ("" if good else f"   (thesis: {want})"))
def mcn(b, c):
    n = b + c; return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
def holm(ps):
    o = sorted(range(len(ps)), key=lambda i: ps[i]); out = [0] * len(ps); m = 0
    for r, i in enumerate(o): m = max(m, min(1, (len(ps) - r) * ps[i])); out[i] = m
    return out
import ast
def _fix(d):
    # the public copies of Study 1 store some fields as text (answers quoting a third-party guide were blanked)
    if isinstance(d.get("pred"), str): d["pred"] = ast.literal_eval(d["pred"]) if d["pred"].startswith("[") else []
    for k in ("top1", "top3"):
        if isinstance(d.get(k), str): d[k] = d[k] == "True"
    return d
jl = lambda f: [_fix(json.loads(l)) for l in open(f, encoding="utf-8")]

print("== Study 1 (Chapter 5)")
gt = {r["case_id"]: r["gt_primary"] for r in csv.DictReader(open(os.path.join(V, "ground_truth.csv"), encoding="utf-8"), delimiter=";")}
S1 = {(d["arm"], d["case"]): d for d in jl(P("results_raw.jsonl"))}
cases = sorted({c for a, c in S1 if a == "C"})
e3 = lambda D, a, c: (a, c) in D and gt[c] in D[(a, c)]["pred"][:3]
acc3 = lambda D, a, c: (a, c) in D and D[(a, c)]["top3"]
check("Table 5.2 Qwen2.5 7B exact top-3, M1/M2/M3/M4", [sum(e3(S1, a, c) for c in cases) for a in "ABCD"], [20, 23, 33, 14])
for name, f, want in [("Llama 3.1 8B", "results_raw_llama3-1-8b.jsonl", [24, 20, 33, 12]), ("Mistral 7B", "results_raw_mistral-7b.jsonl", [30, 19, 28, 14])]:
    D = {(d["arm"], d["case"]): d for d in jl(P(f))}
    check(f"Table 5.2 {name} M1/M2/M3/M4", [sum(e3(D, a, c) for c in cases) for a in "ABCD"], want)
pairs = [("C", "D"), ("C2", "D"), ("C", "A"), ("C", "BP"), ("C", "B"), ("C2", "B"), ("B", "A"), ("C2", "C"), ("E", "C")]
for lab, fn in [("exact", e3), ("accepted", acc3)]:
    sp = [(sum(fn(S1, x, c) and not fn(S1, y, c) for c in cases), sum(fn(S1, y, c) and not fn(S1, x, c) for c in cases)) for x, y in pairs]
    hp = holm([mcn(b, c) for b, c in sp])
    check(f"Table 5.3 {lab} splits", sp, {"exact": [(21, 2), (23, 4), (16, 3), (15, 3), (13, 3), (16, 6), (8, 5), (4, 4), (1, 3)],
                                        "accepted": [(27, 4), (22, 3), (16, 3), (18, 6), (16, 5), (16, 9), (7, 5), (3, 7), (4, 2)]}[lab])
    check(f"Table 5.3 {lab} Holm p (3 dp)", [round(p, 3) for p in hp], {"exact": [0.001, 0.002, 0.031, 0.045, 0.106, 0.21, 1.0, 1.0, 1.0], "accepted": [0.0, 0.001, 0.031, 0.136, 0.136, 0.918, 1.0, 1.0, 1.0]}[lab])
CF = {(d["arm"], d["case"]): d for f in ("h2_control_raw_C.jsonl", "h2_control_raw_CF.jsonl") for d in jl(P(f))}
b = sum(e3(CF, "C", c) and not e3(CF, "CF", c) for c in cases); c_ = sum(e3(CF, "CF", c) and not e3(CF, "C", c) for c in cases)
check("5.3 content control: cards vs CF exact top-3 (C, CF, split, p)", (sum(e3(CF, "C", c) for c in cases), sum(e3(CF, "CF", c) for c in cases), (b, c_), round(mcn(b, c_), 3)), (33, 29, (8, 4), 0.388))
CN = {(d["arm"], d["case"]): d for d in jl(P("results_raw_cn.jsonl"))}
c57 = sorted({c for a, c in CN if a == "CN"})
b = sum(e3(CN, "C", c) and not e3(CN, "CN", c) for c in c57); c_ = sum(e3(CN, "CN", c) and not e3(CN, "C", c) for c in c57)
check("5.3 cards without failure modes (C, CN, A on 57; split; p)", ([sum(e3(CN, a, c) for c in c57) for a in ("C", "CN", "A")], (b, c_), round(mcn(b, c_), 3)), ([35, 32, 20], (7, 4), 0.549))

print("== Held-out configurations (Chapters 6-8)")
from load import cfg, gold, ex, cset, L
held = [i for i in L if L[i]["set"].startswith("test_") and L[i]["set"] != "test_A"]
first = {k: sum(ex(k, i) for i in held if i in cfg[k]) for k in ("M5", "Q32B", "M7", "Q27_1call", "M7+log", "M7+hist")}
m6 = sum(L[i]["graph+G_primary"] == "1" for i in held); nop = sum(L[i]["R_nopack_primary"] == "1" for i in held)
check("Table 6.3/6.4 exact first of 101: M5, M6, Qwen2.5 32B, no pack, M7 three steps, single call, +log, +cases",
      [first["M5"], m6, first["Q32B"], nop, first["M7"], first["Q27_1call"], first["M7+log"], first["M7+hist"]], [28, 28, 34, 32, 36, 40, 47, 46])
check("Table 6.4 Gemini / Nemotron exact first of 101", [sum(ex(k, i) for i in held) for k in ("Gem", "Nem")], [46, 41])
m2p = dict(re.findall(r'id="([a-z0-9_]+)", part="([a-z0-9_]+)"', open(os.path.join(H, "code", "src", "fmea", "kb_modes.py"), encoding="utf-8").read()))
cand = chk = fin = 0; chance = 0.0
for d in jl(P("R_held_qwen35", "reasoner_steps_held_qwen35.jsonl")):
    p = L[d["id"]]["primary"]; st = d.get("steps") or {}
    parts = list(dict.fromkeys(m2p.get(x.get("mode")) for x in (st.get("analyse") or {}).get("candidates", []) if m2p.get(x.get("mode"))))
    if p in parts: cand += 1; chance += 1 / len(parts)
    rk = list(dict.fromkeys(m2p.get(m) for m in (st.get("check") or {}).get("ranking", []) if m2p.get(m)))
    chk += rk[:1] == [p]; fin += (d.get("ranked_parts") or [None])[0] == p
check("7.1 funnel: confirmed part among candidates / first after check / first after critique", [cand, chk, fin], [81, 41, 36])
check("7.1 chance baseline (sum of 1/k over the 81 cases, rounded)", round(chance), 22)
def rc(f): return {r["id"]: r for r in csv.DictReader(open(P(f)))}
n86 = list(cfg["Nem_det"])
check("8.5 Nemotron initial -> detailed (86)", (sum(ex("Nem", i) for i in n86), sum(ex("Nem_det", i) for i in n86)), (31, 43))
g85 = [i for i in cfg["Gem_det"] if cfg["Gem_det"][i]]
check("8.5 Gemini initial -> detailed (85)", (sum(ex("Gem", i) for i in g85), sum(ex("Gem_det", i) for i in g85)), (38, 35))
H2, H3 = rc("nemotron_ultra/results_H2.csv"), rc("nemotron_ultra/results_H3.csv")
mis = json.load(open(P("check_test", "misleading_checks.json")))
check("8.6 targeted check: recovered of 43 / redirected by misleading result",
      (sum(r["top1"] == r["primary"] for r in H2.values()), sum(H3[i]["top1"] == mis[i]["target"] for i in H3 if i in mis)), (28, 26))

print("== Table G.3 (177 case-comparison pairs)")
import an
rows = json.load(open(P("case_level", "g3_definition.json")))
tot = [0, 0, 0]
for w, s, ids in rows:
    ids = {"held": held, "all": list(gold), "nem86": n86, "gem85": g85, "dev": list(cfg["ref27"])}[ids]
    o = an.compare(w, s, ids, ""); r = o["rank"]
    tot = [tot[0] + o["weak_only"], tot[1] + r.get(2, 0), tot[2] + r.get(2, 0) + r.get(3, 0)]
check("G.3 totals (pairs, rank 2, top 3)", tot, [177, 109, 141])

print("== Label checks (3.4.2)")
from openpyxl import load_workbook
s1 = list(load_workbook(P("label_audit", "label_audit_step1_RETURNED_AI.xlsx"), data_only=True)["Step 1 - blind"].iter_rows(values_only=True))[1:]
J = [(r[1], r[5]) for r in s1 if not (r[5] == "unclear" or r[8] == "not confirmed")]
agree = sum(p == L[c]["primary"] for c, p in J)
a = [p for _, p in J]; bb = [L[c]["primary"] for c, _ in J]; ca, cb = collections.Counter(a), collections.Counter(bb)
pe = sum(ca[t] * cb[t] for t in set(a) | set(bb)) / len(J) ** 2; kap = (agree / len(J) - pe) / (1 - pe)
miss = lambda c: not ex("M7", c)
check("Audit: resolvable, primary agreement, kappa, misses k/n, hits k/n",
      (len(J), agree, round(kap, 3), (sum(p == L[c]["primary"] for c, p in J if miss(c)), sum(miss(c) for c, _ in J)), (sum(p == L[c]["primary"] for c, p in J if not miss(c)), sum(not miss(c) for c, _ in J))),
      (24, 23, 0.953, (12, 13), (11, 11)))
ws = load_workbook(P("final_batch_adjudication_step2_chatgpt.xlsx"), data_only=True)["Step 2 - verdicts"]
v = collections.Counter(r[11].split(" but")[0] if r[11] else None for r in list(ws.iter_rows(values_only=True))[1:] if r[0])
check("ChatGPT final-batch labels: agree / agree with primary only / disagree", (v["agree"], v["agree with primary"], v["disagree"]), (10, 17, 5))
print("\nALL PASS" if ok_all else "\nSOME CHECKS FAILED")
