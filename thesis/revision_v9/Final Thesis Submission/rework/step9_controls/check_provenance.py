"""Supervisor review 12: provenance of the checks the loop asked (101 held-out, reliable answers, 3 checks).
For each asked check, the failure modes it bears on = modes of the shortlisted parts with P(symptom | mode) >= 0.5.
Each mode is classified from agent/eval/fmea_source_audit.csv:
  D  = supported by its cited source, and the source includes a document (BOM, MAN, CFG, DOC, KLP)
  P  = supported by its cited source, but the source is physical reasoning only (PHY)
  O  = supported by other evidence (generic guide, Klipper common errors, a development case)
  U  = not checked, or engineering reasoning only
A check counts as documentation-backed if at least one of its modes is D, and fully if all are D.
Note: the audit checked that each failure mode exists in its source; the symptom links themselves are engineering estimates."""
import sys, os, csv, random, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "step5_checkloop_sim"))
import step5 as S
E = S.E
AUD = {r["mode"]: r for r in csv.DictReader(open(os.path.join(HERE, "..", "..", "..", "agent", "eval", "fmea_source_audit.csv"), encoding="utf-8-sig"))}
def cls(m):
    r = AUD.get(m)
    if r is None: return "U"
    st, ty = r["status"], r["source types"]
    if st.startswith("supported (auto)"):
        return "D" if any(k in ty for k in ("BOM", "MAN", "CFG", "DOC", "KLP")) else "P"
    if st.startswith("supported"): return "O"
    return "U"
print("modes by class:", collections.Counter(cls(m) for m in E.MODES))
asked_all = []; per_case_success = {}
for c in S.held:
    truth = S.ALL[c]["primary"]; cands = S.shortlist(c); pm, ev, pmf = S.prior(c, cands, "mix"); asked = []
    for _ in range(3):
        sid = S.choose(pm, ev, asked)
        if sid is None: break
        asked.append(sid); pm = S.update(pm, sid, S.pyes_true(pmf, truth, sid) >= 0.5)
        modes = [m for m in E.MODES if E.MODES[m]["part"] in cands and E.p_sym(m, sid) >= 0.5]
        asked_all.append((c, sid, [cls(m) for m in modes]))
    per_case_success[c] = S.part_dist(pm)[0] == truth
n = len(asked_all)
anyD = sum("D" in k for _, _, k in asked_all); allD = sum(bool(k) and all(x == "D" for x in k) for _, _, k in asked_all)
noD = [k for _, _, k in asked_all if "D" not in k]
L = [f"Checks asked: {n} in {len(S.held)} cases (mean {n/len(S.held):.2f}); distinct symptoms {len({s for _, s, _ in asked_all})}",
     f"At least one documentation-backed mode: {anyD} ({anyD/n:.0%}); all modes documentation-backed: {allD} ({allD/n:.0%})",
     f"No documentation-backed mode: {len(noD)}; their modes by class: {dict(collections.Counter(x for k in noD for x in k))}",
     f"All modes behind asked checks, by class: {dict(collections.Counter(x for _, _, k in asked_all for x in k))}",
     f"Symptom types asked: {dict(collections.Counter(E.S[s][1] for _, s, _ in asked_all))}"]
open(os.path.join(HERE, "RESULTS_check_provenance.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))
