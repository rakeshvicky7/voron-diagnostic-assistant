"""Reproduces every number of the supplementary AI label audit (Dec 2026).
Run from the agent folder:  python eval/label_audit/analyse_audit.py   -> eval/label_audit/audit_results.md
Inputs: the two returned workbooks, the private sample key, eval/case_ledger.csv and the stored three-step Qwen3.5 27B answers.
No model is run."""
import csv, json, re, math, collections, pathlib
from math import comb
from openpyxl import load_workbook
E = pathlib.Path(__file__).resolve().parents[1]; D = E / "label_audit"
s1 = list(load_workbook(D / "label_audit_step1_RETURNED_AI.xlsx", data_only=True)["Step 1 - blind"].iter_rows(values_only=True))[1:]
s2 = {r[1]: r for r in list(load_workbook(D / "label_audit_step2_RETURNED_AI.xlsx", data_only=True)["Step 2 - verdicts"].iter_rows(values_only=True))[1:]}
# miss/hit group: from the private key if present, otherwise re-derived from the stored three-step Qwen3.5 27B answers
if (D / "sample_key_do_not_send.csv").exists():
    key = {r["case"]: r["group_reference_M7_three_step_Qwen3.5_27B"] for r in csv.DictReader(open(D / "sample_key_do_not_send.csv"))}
else:
    _L = {r["id"]: r["primary"] for r in csv.DictReader(open(E / "case_ledger.csv", encoding="utf-8"))}
    _F = {json.loads(l)["id"]: (json.loads(l).get("ranked_parts") or [None])[0] for l in open(E / "R_held_qwen35/reasoner_steps_held_qwen35.jsonl", encoding="utf-8")}
    key = {c: ("hit" if _F.get(c) == _L[c] else "miss") for c in _L}
L = {r["id"]: r for r in csv.DictReader(open(E / "case_ledger.csv", encoding="utf-8"))}
def acc(c): return set(L[c]["accepted"].split()) | {L[c]["primary"]}
out = ["# Supplementary AI label audit – reproduced results", "", "Reviewer: GPT-6.2 (high reasoning effort, temporary chat, web browsing); see ADDENDUM_2026-12-13.md.", ""]
# ---- prespecified endpoints (protocol.md)
unres = [r[1] for r in s1 if r[5] == "unclear" or r[8] == "not confirmed"]
J = [(r[1], r[5]) for r in s1 if r[1] not in unres]
n = len(J); k = sum(p == L[c]["primary"] for c, p in J); ka = sum(p in acc(c) for c, p in J)
z = 1.959964; ph = k / n; d = 1 + z * z / n; ce = (ph + z * z / (2 * n)) / d; h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / d
a = [p for _, p in J]; b = [L[c]["primary"] for c, _ in J]; ca, cb = collections.Counter(a), collections.Counter(b)
pe = sum(ca[t] * cb[t] for t in set(a) | set(b)) / n / n; kap = (ph - pe) / (1 - pe)
grp = {g: [(c, p) for c, p in J if key[c] == g] for g in ("miss", "hit")}
def fisher(a1, b1, c1, d1):
    N = a1 + b1 + c1 + d1; r1 = a1 + b1; k1 = a1 + c1
    pr = lambda x: comb(r1, x) * comb(N - r1, k1 - x) / comb(N, k1); p0 = pr(a1)
    return min(1.0, sum(pr(x) for x in range(max(0, k1 - (N - r1)), min(r1, k1) + 1) if pr(x) <= p0 + 1e-12))
mk = sum(p == L[c]["primary"] for c, p in grp["miss"]); hk = sum(p == L[c]["primary"] for c, p in grp["hit"])
fp = fisher(mk, len(grp["miss"]) - mk, hk, len(grp["hit"]) - hk)
v = collections.Counter(r[7] for r in s2.values())
out += ["## Prespecified endpoints (protocol.md)", "",
        f"- Cases: 30 (15 misses, 15 hits); unresolved in Step 1 ('unclear' / 'not confirmed'), excluded as specified: {len(unres)} ({', '.join(unres)}; {sum(key[c]=='miss' for c in unres)} misses, {sum(key[c]=='hit' for c in unres)} hits)",
        f"- Primary agreement (blind part = primary label): {k}/{n} = {100*ph:.1f}% (Wilson 95% CI {100*(ce-h):.1f}–{100*(ce+h):.1f}%)",
        f"- Blind part within the accepted set: {ka}/{n}",
        f"- Cohen's kappa (blind part vs primary label, {n} cases): {kap:.3f}",
        f"- Misses: {mk}/{len(grp['miss'])}; hits: {hk}/{len(grp['hit'])}; two-sided Fisher exact p = {fp:.3f}",
        f"- Step 2 verdicts: agree {v['agree']}, agree with primary but not all alternatives {v['agree with primary but not all alternatives']}, disagree {v['disagree']}, cannot judge {v['cannot judge']}",
        f"- Disagreements on the primary: " + "; ".join(f"{c}: label {L[c]['primary']}, blind {p}" for c, p in J if p != L[c]["primary"]), ""]
# ---- sensitivity: three-step Qwen3.5 27B
F = {}
for l in open(E / "R_held_qwen35/reasoner_steps_held_qwen35.jsonl", encoding="utf-8"):
    dd = json.loads(l); F[dd["id"]] = (dd.get("ranked_parts") or [None])[0]
held = [c for c in L if L[c]["set"].startswith("test_") and L[c]["set"] != "test_A"]
def score(ids, ov={}):
    return sum(F.get(c) == L[c]["primary"] for c in ids), sum(F.get(c) in ov.get(c, acc(c)) for c in ids), len(ids)
dis = [c for c, p in J if p != L[c]["primary"]]
ov = {}
for c, r in s2.items():
    rem = re.findall(r"[Rr]emove ([a-z_0-9]+)", r[8] or "")
    if rem: ov[c] = acc(c) - set(rem)
aff = [c for c in ov if F.get(c) in acc(c) and F.get(c) not in ov[c]]
rows = [("Original (thesis)", score(held)),
        (f"Prespecified: without the disputed primary label ({', '.join(dis)})", score([c for c in held if c not in dis])),
        ("Exploratory: also without the six unresolved cases", score([c for c in held if c not in dis and c not in unres])),
        ("Exploratory: alternatives challenged in Step 2 removed", score(held, ov))]
out += ["## Sensitivity: three-step Qwen3.5 27B, held-out cases (exact first / accepted first)", "", "| Analysis | Exact first | Accepted first | n |", "|---|---|---|---|"]
out += [f"| {lab} | {e} | {a2} | {m} |" for lab, (e, a2, m) in rows]
out += ["", f"Challenged alternatives that changed first-rank credit: {', '.join(aff)}.", "",
        "The original results are not changed; no label was edited. The audit does not establish human inter-rater reliability and does not show that labels are equally reliable for misses and hits (small samples)."]
(D / "audit_results.md").write_text("\n".join(out) + "\n", encoding="utf-8"); print("\n".join(out))
