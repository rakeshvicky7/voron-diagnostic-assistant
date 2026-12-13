"""Builds the data file of the static thesis replay page (docs/replay_data.js) from the stored outputs.
    python thesis/build_replay.py       (run from the repository root)"""
import csv, json, os, re, ast, glob
from openpyxl import load_workbook
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "results"); V = os.path.join(H, "evaluation"); C = os.path.join(H, "code", "data")
OUT = os.path.join(os.path.dirname(H), "docs", "replay_data.js")
pack = open(os.path.join(C, "knowledge_pack.txt"), encoding="utf-8").read()
names = dict(re.findall(r"^PART ([a-z0-9_]+) \| ([^|]+) \|", pack, re.M)); names = {k: v.strip() for k, v in names.items()}
m2p = dict(re.findall(r'id="([a-z0-9_]+)", part="([a-z0-9_]+)"', open(os.path.join(H, "code", "src", "fmea", "kb_modes.py"), encoding="utf-8").read()))
mname = dict(re.findall(r"FAILURE ([a-z0-9_]+): ([^.]+)\.", pack))
L = {r["id"]: r for r in csv.DictReader(open(os.path.join(R, "case_ledger.csv"), encoding="utf-8"))}
for r in csv.DictReader(open(os.path.join(R, "counterfactual", "results_F1.csv"), encoding="utf-8")):   # the 43 development cases are not in the ledger
    if r["id"] not in L:
        L[r["id"]] = {"set": r["set"], "primary": r["primary"], "accepted": r["ok"], "real": "", "graph_top3": "", "R_pack_top3": ""}
cases = {}
# reports and sources
ws = load_workbook(os.path.join(V, "Test_Set_v2.xlsx"), read_only=True)["Test_Cases"]; rows = list(ws.iter_rows(values_only=True)); hd = rows[0]
for r in rows[1:]:
    d = dict(zip(hd, r))
    if d["Case ID"]:
        src = d["Source / grounding"] or ""
        cases[d["Case ID"]] = {"report": d["Symptom (technician wording, paraphrased)"], "source": src if str(src).startswith("http") else (d.get("Independent source (grounding)") or src),
                               "kind": "constructed" if str(d["Type"]).startswith("Constructed") else "real", "cause": d["Ground-truth cause"], "evidence": d["Evidence strength"]}
for f in sorted(glob.glob(os.path.join(C, "heldout_cases*.json"))) + [os.path.join(C, "practice_cases.json")]:
    for x in json.load(open(f, encoding="utf-8")):
        cases[x["id"]] = {"report": x["opener"], "source": x.get("source", ""), "kind": "real", "cause": x.get("cause", ""), "evidence": x.get("evidence", "")}
full = json.load(open(os.path.join(V, "full_reports.json"), encoding="utf-8"))
# configurations
def jl(p): return [json.loads(l) for l in open(p, encoding="utf-8")]
def csvtop(p): return {r["id"]: ([r["top1"]] + [x for x in r["top3"].split() if x != r["top1"]])[:3] if r.get("top1") else r["top3"].split()[:3] for r in csv.DictReader(open(p, encoding="utf-8"))}
cfgs = {}
S1 = {}
for d in jl(os.path.join(R, "results_raw.jsonl")):
    p = d["pred"]; p = ast.literal_eval(p) if isinstance(p, str) and p.startswith("[") else (p or [])
    S1.setdefault(d["case"], {})[d["arm"]] = p[:3]
steps = {d["id"]: d for d in jl(os.path.join(R, "R_held_qwen35", "reasoner_steps_held_qwen35.jsonl"))}
def steps_parts(p): return {d["id"]: (d.get("ranked_parts") or [])[:3] for d in jl(p)}
held_cfg = [("M5 failure model", {i: L[i]["graph_top3"].split()[:3] for i in L if L[i]["graph_top3"]}),
            ("M7 Qwen2.5 32B, three steps", {i: L[i]["R_pack_top3"].split()[:3] for i in L if L[i]["R_pack_top3"]}),
            ("M7 Qwen3.5 27B, three steps", {i: (d.get("ranked_parts") or [])[:3] for i, d in steps.items()}),
            ("Qwen3.5 27B, single call", csvtop(os.path.join(R, "counterfactual", "results_F1.csv"))),
            ("Gemini 3.5 Flash Lite, single call", csvtop(os.path.join(R, "gemini_lite", "results_G1.csv"))),
            ("Nemotron 3 Ultra, single call", csvtop(os.path.join(R, "nemotron_ultra", "results_G1.csv"))),
            ("M9 + simulated log", steps_parts(os.path.join(R, "study_llm", "D_logs", "eval", "reasoner_steps_held_s5_log.jsonl"))),
            ("M9 + three retrieved cases", steps_parts(os.path.join(R, "study_llm", "E_history", "eval", "reasoner_steps_held_s6_mem3.jsonl"))),
            ("Gemini, detailed report", csvtop(os.path.join(R, "gemini_lite", "results_H1.csv"))),
            ("Nemotron, detailed report", csvtop(os.path.join(R, "nemotron_ultra", "results_H1.csv"))),
            ("Nemotron, + targeted check", csvtop(os.path.join(R, "nemotron_ultra", "results_H2.csv"))),
            ("Nemotron, + misleading check", csvtop(os.path.join(R, "nemotron_ultra", "results_H3.csv")))]
s1_names = {"A": "M1 no documentation", "B": "M2 documentation as text", "C": "M3 component cards", "D": "M4 generic guide", "C2": "C2 cards without part ids", "BP": "BP text + machine values", "E": "E cards + guide"}
checks = json.load(open(os.path.join(R, "check_test", "checks.json"), encoding="utf-8")); mis = json.load(open(os.path.join(R, "check_test", "misleading_checks.json"), encoding="utf-8"))
out = []
for cid in sorted(L, key=lambda c: (c[0], int(re.sub(r"\D", "", c) or 0))):
    l = L[cid]; info = cases.get(cid, {})
    item = {"id": cid, "set": l["set"], "kind": info.get("kind", "real" if l["real"] == "True" or cid[0] in "RPH" else "constructed"), "report": info.get("report", ""),
            "source": info.get("source", ""), "evidence": info.get("evidence", ""), "cause": info.get("cause", ""),
            "primary": l["primary"], "accepted": [a for a in l["accepted"].split() if a != l["primary"]], "study1": {}, "configs": []}
    if cid in S1: item["study1"] = {s1_names[a]: v for a, v in S1[cid].items() if a in s1_names}
    for nm, D in held_cfg:
        if cid in D and D[cid]: item["configs"].append([nm, D[cid]])
    if cid in steps:
        st = steps[cid].get("steps") or {}
        an = st.get("analyse") or {}; ck = st.get("check") or {}; cr = st.get("critique") or {}
        item["m7"] = {"observations": an.get("observations", []), "candidates": [[c.get("mode"), m2p.get(c.get("mode"), "")] for c in an.get("candidates", [])],
                      "question": an.get("question_if_unclear", ""), "scores": [[c.get("mode"), c.get("score")] for c in ck.get("checks", [])],
                      "ranking": ck.get("ranking", []), "critique": cr.get("problem", ""), "revised": cr.get("revised_ranking", [])}
    if cid in full: item["detailed"] = full[cid].get("report", "")
    if cid in checks: item["check"] = checks[cid].get("check", "")
    if cid in mis: item["misleading"] = {"text": mis[cid].get("check", ""), "target": mis[cid].get("target", "")}
    out.append(item)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
js = "window.REPLAY_DATA=" + json.dumps({"parts": names, "modes": mname, "mode_part": m2p, "cases": out}, ensure_ascii=False, separators=(",", ":")) + ";\n"
open(OUT, "w", encoding="utf-8").write(js)   # GitHub Pages copy
open(os.path.join(os.path.dirname(H), "src", "assistant_v2", "static", "app", "replay_data.js"), "w", encoding="utf-8").write(js)   # copy served by the assistant at /results
print(len(out), "cases ->", OUT, os.path.getsize(OUT) // 1024, "KB")
