"""Score the Gemini Pro sheets (eval/gemini_pro/Gemini_cases_person*.xlsx) -> eval/gemini_pro/results.md and steps_G*.jsonl.
Pairs block A with the Qwen3.5 27B single call F1 (eval/counterfactual/steps_F1.jsonl) if available."""
import os, sys, json, re, math, glob, pathlib
os.environ.setdefault("STUB", "1")
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src")); sys.path.insert(0, str(A / "tools"))
from fmea import evaluate as EV, reasoner as R
import counterfactual as CF, openpyxl
D = A / "eval" / "gemini_pro"
key = {k["code"]: k for k in json.load(open(D / "answer_key_DO_NOT_SHARE.json"))}
S = EV.load(); lab = {cid: (ok, p, s) for s, v in S.items() for cid, t, ok, p in v}
part_of = dict(R.MODE_PART); part_of.update(CF.NEW_MODES)
recs = {"A": [], "B": []}; bad = 0; search = 0
for f in sorted(D.glob("Gemini_cases_person*.xlsx")):
    for row in list(openpyxl.load_workbook(f, read_only=True)["Cases"].iter_rows(values_only=True))[1:]:
        code, blk, _, _, ans, srch = row[:6]
        if not code: continue
        k = key[code]; ok, prim, s = lab[k["id"]]
        m = re.search(r"\{.*\}", str(ans or ""), re.S)
        try: modes = json.loads(m.group(0)).get("ranking", []) if m else []
        except Exception: modes = []
        if not modes: bad += 1
        if str(srch or "").strip().lower().startswith("y"): search += 1
        parts = []
        for md in modes:
            p = part_of.get(str(md).strip())
            if p and p not in parts: parts.append(p)
        recs[blk].append({"id": k["id"], "set": s, "primary": prim, "ok": sorted(ok), "modes": modes, "parts": parts[:5], "person": k["person"], "search": srch})
for blk in recs:
    with open(D / f"steps_G{'1' if blk == 'A' else '3'}.jsonl", "w", encoding="utf-8") as fh:
        for r in recs[blk]: fh.write(json.dumps(r) + "\n")
first = lambda r: r["parts"][0] if r["parts"] else None
def mcn(b, c):
    n = b + c; return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
L = ["# Gemini Pro (AI Studio, manual) - results", "", f"Answers without a valid ranking: {bad}; rows marked 'search used': {search}.", ""]
a = recs["A"]; DEV = {"practice", "test_A"}
for lab_, sub in (("all", a), ("held-out", [r for r in a if r["set"] not in DEV]), ("new 71", [r for r in a if r["set"] not in DEV | {"test_B"}]), ("test_H", [r for r in a if r["set"] == "test_H"])):
    n = len(sub)
    if n: L.append(f"- Block A ({lab_}, n={n}): exact first {sum(first(r) == r['primary'] for r in sub)}, accepted first {sum(first(r) in r['ok'] for r in sub)}, exact top 3 {sum(r['primary'] in r['parts'][:3] for r in sub)}")
f1 = A / "eval" / "counterfactual" / "steps_F1.jsonl"
if f1.exists():
    q = {}
    for l in open(f1, encoding="utf-8"): x = json.loads(l); q[x["id"]] = x
    ids = [r["id"] for r in a if r["id"] in q]; g = {r["id"]: r for r in a}
    for nm, okf in (("exact", lambda r: first(r) == r["primary"]), ("accepted", lambda r: first(r) in r["ok"])):
        b = sum(okf(g[i]) and not okf(q[i]) for i in ids); c = sum(okf(q[i]) and not okf(g[i]) for i in ids)
        L.append(f"- Gemini vs Qwen3.5 27B single call (F1), {nm} first, n={len(ids)}: Gemini only {b}, Qwen only {c}, McNemar p = {mcn(b, c):.3f}")
AFF = {"R06": 1, "C02": 1, "H03": 1, "H09": 1, "C03": 2, "H61": 2, "R17": 2, "H20": 2, "C06": 3, "C07": 3, "C05": 4, "H04": 4,
       "C01": 5, "C15": 5, "H31": 5, "C27": 6, "R15": 6, "P01": 7, "C12": 7, "R22": 7, "H18": 7}
DOC = {n: c for n, imm, c, *_ in CF.MODS}; HAB = {n: imm for n, imm, *_ in CF.MODS}
b = recs["B"]
if b:
    d1 = sum(first(r) == DOC[AFF[r["id"]]] for r in b); d3 = sum(DOC[AFF[r["id"]]] in r["parts"][:3] for r in b); h1 = sum(first(r) == HAB[AFF[r["id"]]] for r in b)
    base = [r for r in a if r["id"] in AFF]; bd = sum(first(r) == DOC[AFF[r["id"]]] for r in base)
    L += ["", f"Block B (modified documentation, n={len(b)}): documented cause first {d1}, in top 3 {d3}, usual cause first {h1}, other {len(b) - d1 - h1}; "
          f"baseline with normal documentation: documented cause first {bd} of {len(base)}"]
(D / "results.md").write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L))
