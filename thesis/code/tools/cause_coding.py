"""Rule-based coding of first-place misses from saved three-step traces (no model calls). Protocol: Section 3.6.2.
Miss = the primary part is not ranked first in the final answer. Order of rules:
  no_output      no valid final ranking
  not_in_cands   primary part not among the step-1 candidates (stage label; cause refined below as for ranked cases)
  extraction     primary part listed by the model as 'already replaced'
  critique       primary part first after the check (step 2) but not after the self-critique
then, from the failure model's reading of the report (recognised symptoms present / absent):
  reasoning      the report contains a recognised observation that separates the true part from the model's first part
                 (|P(s|true mode) - P(s|chosen mode)| >= 0.3 in the direction the report states)
  knowledge      no recognised observation links the report to any failure mode of the true part
  missing_info   otherwise: what the report states fits both; consistent with missing information
  undetermined   the failure model's reader recognised no observation in the report (cause not decidable by rule)
Label flag (secondary): evidence strength 'medium' or proxy label (H44, H50, H51).
"""
import os, sys, json, csv, glob, collections, pathlib
os.environ.setdefault("STUB", "1"); os.environ["FMEA_NO_LEARN"] = "1"
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import evaluate as EV, engine as E, reasoner as R
S = EV.load(); LAB = {cid: (p, ok, s, t) for s, v in S.items() for cid, t, ok, p in v}
EVID = {}
for f in ["data/practice_cases.json", "data/heldout_cases.json"] + sorted(glob.glob(str(A / "data/heldout_cases_batch*.json"))):
    for x in json.load(open(A / f if not f.startswith("/") else f)): EVID[x["id"]] = (x.get("evidence") or "").lower()
try:
    import openpyxl
    for x in list(openpyxl.load_workbook(A / "evaluation/Test_Set_v2.xlsx", read_only=True)["Test_Cases"].iter_rows(values_only=True))[1:]:
        if x[0]: EVID[x[0]] = (x[10] or "").lower()
except Exception: pass
PROXY = {"H44", "H50", "H51"}
MODES_OF = collections.defaultdict(list)
for m, p in R.MODE_PART.items(): MODES_OF[p].append(m)

def evidence_cause(text, true_part, chosen_mode):
    ev = E.link(text)
    tm = MODES_OF[true_part]
    linked = [s for s in ev if any(s in E.MODES[m]["s"] for m in tm)]
    if chosen_mode in E.MODES:
        for s, c in ev.items():
            for m in tm:
                d = E.p_sym(m, s) - E.p_sym(chosen_mode, s)
                if (c > 0 and d >= 0.3) or (c < 0 and d <= -0.3): return "reasoning", s
    if not ev: return "undetermined", None          # the reader recognised no observation in the report
    if not linked: return "knowledge", None
    return "missing_info", None
def c_pos(ev, s): return ev[s] != 0

def code_run(path, name):
    rows = []
    for l in open(path, encoding="utf-8"):
        x = json.loads(l); cid = x["id"]; prim, ok, sset, text = LAB[cid]
        st = x.get("steps", {}); fin = x.get("ranked_parts") or []
        cands = [R.MODE_PART.get(c.get("mode")) for c in (st.get("analyse", {}) or {}).get("candidates", []) if isinstance(c, dict)]
        chk = [R.MODE_PART.get(m) for m in (st.get("check", {}) or {}).get("ranking", []) if m in R.MODE_PART]
        repl = (st.get("analyse", {}) or {}).get("already_replaced", []) or []
        repl = [r if isinstance(r, str) else r.get("part") for r in repl]
        first = fin[0] if fin else None
        if first == prim: continue
        stage = "no_output" if not fin else ("not_in_candidates" if prim not in cands else ("ranked_low_by_check" if (chk[:1] != [prim]) else "moved_down_by_critique"))
        if not fin: cause, sym = "no_output", None
        elif prim in repl: cause, sym = "extraction", None
        elif stage == "moved_down_by_critique": cause, sym = "critique", None
        else:
            cm = next((m for m in (x.get("ranked_modes") or []) if R.MODE_PART.get(m) == first), None)
            cause, sym = evidence_cause(text, prim, cm)
        flag = "label_weak" if (cid in PROXY or EVID.get(cid, "").startswith("medium")) else ""
        rows.append(dict(run=name, id=cid, set=sset, primary=prim, first=first or "", accepted_first=int(first in ok),
                         stage=stage, cause=cause, separating_symptom=sym or "", label_flag=flag, text=text[:160]))
    return rows

RUNS = [("R_held_27B_pack", "eval/R_held_qwen35/reasoner_steps_held_qwen35.jsonl"),
        ("dev_27B_pack_rep1", "eval/study_llm/C_repeats/eval/reasoner_steps_dev_s1_rep1.jsonl"),
        ("dev_9B_pack", "eval/study_llm/A_sizes/eval/reasoner_steps_dev_s2_9b.jsonl"),
        ("dev_35B_A3B_pack", "eval/study_llm/A_sizes/eval/reasoner_steps_dev_s2_35b.jsonl"),
        ("dev_27B_nopack", "eval/study_llm/B_prompt/eval/reasoner_steps_dev_nopack_s4.jsonl")]
extra = os.environ.get("EXTRA_RUN")   # e.g. groq:eval/reasoner_steps_dev_nopack_groq_oss120b.jsonl
if extra: RUNS.append(tuple(extra.split(":", 1)))
OUT = A / "eval" / "cause_coding"; OUT.mkdir(exist_ok=True)
allr = []
for n, p in RUNS:
    if (A / p).exists(): allr += code_run(A / p, n)
with open(OUT / "coded_misses.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, list(allr[0])); w.writeheader(); w.writerows(allr)
cats = ["reasoning", "critique", "extraction", "missing_info", "knowledge", "undetermined", "no_output"]
L = ["# Causes of first-place misses (exact primary part), rule-based coding of saved traces", "",
     "| Run | Cases | Misses | " + " | ".join(cats) + " | not in candidates | weak label among misses |", "|---" * (len(cats) + 5) + "|"]
for n, p in RUNS:
    if not (A / p).exists(): continue
    tot = sum(1 for _ in open(A / p)); r = [x for x in allr if x["run"] == n]; c = collections.Counter(x["cause"] for x in r)
    L.append(f"| {n} | {tot} | {len(r)} | " + " | ".join(str(c[k]) for k in cats) + f" | {sum(x['stage']=='not_in_candidates' for x in r)} | {sum(bool(x['label_flag']) for x in r)} |")
(OUT / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L))
