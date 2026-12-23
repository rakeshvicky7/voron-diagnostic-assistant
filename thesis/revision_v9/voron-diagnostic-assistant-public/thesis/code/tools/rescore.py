"""Rescoring analyses from stored answers (no model runs), as committed in Chapter 3 (3.4.3, 3.5.3).
    python tools/rescore.py          writes eval/rescore/rescore_results.md
A  Held-out configurations by evidence set (101 held-out, 71 new, 32 test_H) and by subset (real, high-confidence labels,
   Voron 0.x, constructed): exact part first and accepted part first.
B  H3: advantage of M3 (arm C) over M4 (arm D) per guide-coverage group, Study 1, exact part in top 3, three models;
   paired Newcombe interval per group; Freeman-Halton exact test of the win balance among discordant cases.
C  Counterfactual by split: documented cause first on the 21 affected cases, development vs held-out."""
import os, sys, json, csv, glob, re, pathlib, itertools
from math import sqrt, comb, lgamma, exp
os.environ.setdefault("STUB", "1")
A = pathlib.Path(__file__).resolve().parents[1]; ROOT = A.parent; sys.path.insert(0, str(A / "src"))
from fmea import evaluate as EV
OUT = A / "eval" / "rescore"; OUT.mkdir(exist_ok=True)
S = EV.load(); META = {}
for s, v in S.items():
    for c, t, ok, p in v: META[c] = {"set": s, "primary": p, "ok": set(ok)}
HELD = [c for c, m in META.items() if m["set"].startswith("test_") and m["set"] != "test_A"]
NEW = [c for c in HELD if META[c]["set"] != "test_B"]; TH = [c for c in HELD if META[c]["set"] == "test_H"]

# ---------- label strength and printer of origin
from openpyxl import load_workbook
ws = load_workbook(ROOT / "evaluation" / "Test_Set_v2.xlsx")["Test_Cases"]
S1 = {r[0]: r for r in list(ws.iter_rows(values_only=True))[1:] if r[0]}
def strength(txt):
    t = (txt or "").lower()
    return "constructed" if t.startswith("constructed") else "medium-high" if t.startswith("medium-high") else \
           "high" if t.startswith("high") else "medium" if t.startswith("medium") else "?"
V0 = re.compile(r"(?i)(v0\b|v0\.|voron 0|voron zero|0\.1|0\.2)")
NOT_V0 = re.compile(r"(?i)(2\.4|trident|ender|neptune|klipper printer|other printer)")
for f in glob.glob(str(A / "data" / "heldout_cases*.json")):
    for x in json.load(open(f, encoding="utf-8")):
        if x["id"] in META:
            META[x["id"]]["strength"] = strength(x["evidence"]); m = x["machine"]
            m0 = m.split("(")[0]; META[x["id"]]["v0"] = bool(V0.search(m0)) and not NOT_V0.search(m0)
for c, r in S1.items():
    if c in META: META[c]["strength"] = strength(r[10]); META[c]["v0"] = True; META[c]["cover"] = r[11]
REAL = [c for c in HELD if META[c].get("strength") not in ("constructed", None)]
SUBSETS = [("held-out", HELD), ("new 71", NEW), ("test_H", TH), ("real", REAL),
           ("high-confidence labels", [c for c in REAL if META[c]["strength"] == "high"]),
           ("Voron 0.x (real)", [c for c in REAL if META[c].get("v0")]),
           ("Voron 0.x among new 71", [c for c in NEW if META[c].get("v0")]),
           ("constructed", [c for c in HELD if META[c].get("strength") == "constructed"])]

# ---------- configurations: per case (exact_first, accepted_first)
CONF = {}
L = {r["id"]: r for r in csv.DictReader(open(A / "eval/case_ledger.csv", encoding="utf-8"))}
for name, col in [("M5 failure model", "graph"), ("M6 failure model + Qwen 2.5 7B (G)", "graph+G"),
                  ("M7 Qwen 2.5 32B, three steps", "R_pack"), ("M7 Qwen 2.5 32B, no pack", "R_nopack"),
                  ("M7 Qwen 2.5 32B, one call", "oneshot"), ("M7 Qwen 2.5 32B + failure model", "graph+R")]:
    CONF[name] = {c: (L[c][col + "_primary"] == "1", L[c][col] == "1") for c in L
                  if not (col + "_top3" in L[c] and L[c][col + "_top3"] == "")}   # empty top 3 = configuration not run on the case
def steps(path, key):
    out = {}
    for l in open(path, encoding="utf-8"):
        d = json.loads(l); c = d["id"]
        if c not in META: continue
        parts = d.get(key) or []
        out[c] = (parts[:1] == [META[c]["primary"]], bool(parts) and parts[0] in META[c]["ok"])
    return out
CONF["M7 Qwen3.5 27B, three steps"] = steps(A / "eval/R_held_qwen35/reasoner_steps_held_qwen35.jsonl", "ranked_parts")
CONF["M9 27B + simulated log"] = steps(A / "eval/study_llm/D_logs/eval/reasoner_steps_held_s5_log.jsonl", "ranked_parts")
CONF["M9 27B + 3 similar cases"] = steps(A / "eval/study_llm/E_history/eval/reasoner_steps_held_s6_mem3.jsonl", "ranked_parts")
for name, f in [("Qwen3.5 27B, one call (F1)", "counterfactual/steps_F1.jsonl"), ("Qwen3.5 9B, one call (F5)", "counterfactual/steps_F5.jsonl"),
                ("Gemini 3.5 Flash Lite, one call", "gemini_lite/steps_G1.jsonl"), ("Nemotron 3 Ultra 550B, one call", "nemotron_ultra/steps_G1.jsonl")]:
    CONF[name] = steps(A / "eval" / f, "parts")

Lines = ["# Rescoring analyses (no model runs; tools/rescore.py)", "",
         "## A. Held-out results by evidence set and subset: exact part first (accepted part first)", "",
         "Subset sizes: " + "; ".join(f"{n} {len(ids)}" for n, ids in SUBSETS), "",
         "| Configuration | " + " | ".join(n for n, _ in SUBSETS) + " |", "|---|" + "---|" * len(SUBSETS)]
for name, res in CONF.items():
    cells = []
    for _, ids in SUBSETS:
        ids2 = [c for c in ids if c in res]
        if not ids2: cells.append("-"); continue
        e = sum(res[c][0] for c in ids2); a = sum(res[c][1] for c in ids2)
        cells.append(f"{e}/{len(ids2)} {100 * e / len(ids2):.0f} % ({a})")
    Lines.append(f"| {name} | " + " | ".join(cells) + " |")
Lines += ["", "Configurations not run on every case are scored on the cases they answered (n shown per cell).", "Voron 0.x: the reported machine is a Voron V0, V0.1 or V0.2 (Study 1 cases all are); cases from other printers or with an unspecified Voron model are excluded.",
          "High-confidence: label strength 'high' (fix confirmed by the poster or other users)."]

# ---------- B. H3
def wilson(x, n, z=1.959964):
    if n == 0: return (0, 0)
    p = x / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)
def newcombe(a, b, c, d):            # a both right, b only 1, c only 2, d both wrong; difference p1 - p2
    n = a + b + c + d; p1 = (a + b) / n; p2 = (a + c) / n; l1, u1 = wilson(a + b, n); l2, u2 = wilson(a + c, n)
    den = (a + b) * (c + d) * (a + c) * (b + d); phi = (a * d - b * c) / sqrt(den) if den else 0.0
    dl = sqrt(max(0, (p1 - l1) ** 2 - 2 * phi * (p1 - l1) * (u2 - p2) + (u2 - p2) ** 2))
    du = sqrt(max(0, (u1 - p1) ** 2 - 2 * phi * (u1 - p1) * (p2 - l2) + (p2 - l2) ** 2))
    return p1 - p2 - dl, p1 - p2 + du
def lf(n): return lgamma(n + 1)
def freeman_halton(tab):              # rows: groups, columns: (M3 wins, M4 wins)
    rs = [sum(r) for r in tab]; cs = [sum(r[j] for r in tab) for j in range(2)]; N = sum(rs)
    def prob(t): return exp(sum(lf(x) for x in rs) + sum(lf(x) for x in cs) - lf(N) - sum(lf(x) for r in t for x in r))
    p0 = prob(tab); tot = 0.0
    for xs in itertools.product(*[range(min(r, cs[0]) + 1) for r in rs]):
        if sum(xs) != cs[0]: continue
        t = [(x, r - x) for x, r in zip(xs, rs)]
        p = prob(t)
        if p <= p0 * (1 + 1e-9): tot += p
    return min(1.0, tot)
gt = {r["case_id"]: r["gt_primary"] for r in csv.DictReader(open(ROOT / "evaluation" / "ground_truth.csv", encoding="utf-8"), delimiter=";")}
Lines += ["", "## B. H3: advantage of M3 (cards, arm C) over M4 (generic guide, arm D) per guide-coverage group (Study 1, exact part in top 3)", ""]
for f, mdl in [("results_raw.jsonl", "Qwen 2.5 7B"), ("results_raw_llama3-1-8b.jsonl", "Llama 3.1 8B"), ("results_raw_mistral-7b.jsonl", "Mistral 7B")]:
    R = {}
    for l in open(A / "eval" / f, encoding="utf-8"):
        d = json.loads(l)
        if d["arm"] in ("C", "D"): R[(d["arm"], d["case"])] = gt.get(d["case"]) in (d.get("pred") or [])[:3]
    Lines += [f"**{mdl}**", "", "| Coverage | n | M3 right | M4 right | M3 only | M4 only | Advantage (M3 − M4) / n | 95 % paired Newcombe interval |", "|---|---|---|---|---|---|---|---|"]
    tab = []
    for grp, lab in (("Yes", "covered"), ("Partly", "partly"), ("No", "not covered")):
        ids = [c for c, r in S1.items() if r[11] == grp and ("C", c) in R and ("D", c) in R]
        a = sum(R[("C", c)] and R[("D", c)] for c in ids); b = sum(R[("C", c)] and not R[("D", c)] for c in ids)
        c_ = sum(R[("D", c)] and not R[("C", c)] for c in ids); d_ = len(ids) - a - b - c_
        lo, hi = newcombe(a, b, c_, d_); tab.append((b, c_))
        Lines.append(f"| {lab} | {len(ids)} | {a + b} | {a + c_} | {b} | {c_} | {(b - c_) / len(ids):+.2f} | {lo:+.2f} to {hi:+.2f} |")
    Lines += ["", f"Freeman-Halton exact test of the win balance across the three groups (discordant cases only): p = {freeman_halton(tab):.3f}", ""]

# ---------- C. Counterfactual by split
sys.path.insert(0, str(A / "tools"))
AFF = "R06 C02 H03 H09 C03 H61 R17 H20 C06 C07 C05 H04 C01 C15 H31 C27 R15 P01 C12 R22 H18".split()
import counterfactual as CF
MODN = {"R06": 1, "C02": 1, "H03": 1, "H09": 1, "C03": 2, "H61": 2, "R17": 2, "H20": 2, "C06": 3, "C07": 3, "C05": 4, "H04": 4,
        "C01": 5, "C15": 5, "H31": 5, "C27": 6, "R15": 6, "P01": 7, "C12": 7, "R22": 7, "H18": 7}
DM = {n: c for n, imm, c, *_ in CF.MODS}; DOC = {c: DM[n] for c, n in MODN.items()}
Lines += ["## C. Counterfactual: documented cause first on the 21 affected cases, by split", ""]
if DOC:
    dev = [c for c in AFF if c not in HELD]; held = [c for c in AFF if c in HELD]
    Lines += [f"Development {len(dev)}, held-out {len(held)}.", "", "| Run | Development | Held-out | All |", "|---|---|---|---|"]
    for name, f in [("Qwen3.5 27B normal (F1, baseline)", "counterfactual/steps_F1.jsonl"), ("Qwen3.5 27B modified (F3)", "counterfactual/steps_F3.jsonl"),
                    ("Qwen3.5 27B modified, three steps (F4)", "counterfactual/steps_F4.jsonl"), ("Qwen3.5 9B modified (F6)", "counterfactual/steps_F6.jsonl"),
                    ("Gemini Flash Lite modified (G3)", "gemini_lite/steps_G3.jsonl"), ("Nemotron 550B modified (G3)", "nemotron_ultra/steps_G3.jsonl")]:
        R = {json.loads(l)["id"]: json.loads(l) for l in open(A / "eval" / f, encoding="utf-8")}
        def k(ids): return sum((R[c]["parts"] or [""])[0] == DOC[c] for c in ids if c in R)
        Lines.append(f"| {name} | {k(dev)}/{len(dev)} | {k(held)}/{len(held)} | {k(AFF)}/{len(AFF)} |")
else:
    Lines.append("(documented causes not found; see eval/counterfactual/extra_analysis.txt)")
txt = "\n".join(Lines) + "\n"; (OUT / "rescore_results.md").write_text(txt, encoding="utf-8"); print(txt)
