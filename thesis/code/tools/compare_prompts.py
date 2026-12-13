"""Compare the thesis prompt with the reasoning prompts for arm G (graph RAG) and for the symptom graph + arm G.

Run in the agent folder after the runs (see the commands in eval/prompt_test.md):
    py -3.12 tools\\compare_prompts.py            (development cases only)
    py -3.12 tools\\compare_prompts.py --heldout  (adds the held-out cases: do this ONCE, after the prompt is fixed)
Writes eval/prompt_test.md. No model is called here: it only reads the saved runs.
"""
import os, sys, json, math, pathlib
os.environ.setdefault("STUB", "1"); os.environ.setdefault("PYTHONHASHSEED", "0")
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from run_eval import cases
from fmea.engine import rank_text

RUNS = {"plain (thesis)": A / "eval/results_raw.jsonl",
        "reason": A / "eval/results_raw_prompt-reason.jsonl",
        "reason + traps": A / "eval/results_raw_prompt-reason_traps.jsonl"}

def load(f):
    out = {}
    if f.exists():
        for l in open(f, encoding="utf-8"):
            r = json.loads(l)
            if r.get("arm") == "G" and r.get("model", "").startswith("qwen"): out[r["case"]] = r
    return out

def mcnemar(a, b):
    o1 = sum(x and not y for x, y in zip(a, b)); o2 = sum(y and not x for x, y in zip(a, b)); n = o1 + o2
    if n == 0: return o1, o2, 1.0
    return o1, o2, min(1.0, 2 * sum(math.comb(n, i) for i in range(min(o1, o2) + 1)) / 2 ** n)

def score(C, run):
    rows = []
    for c in C:
        r = run.get(c["id"])
        if not r: continue
        g = r["pred"]
        fm = [p for p, _ in rank_text(c["symptom"], 5, g)]      # symptom graph + this G answer (weights 5/3/2)
        rows.append({"id": c["id"], "g1": bool(g) and g[0] == c["primary"], "g3": any(p in c["ok"] for p in g[:3]),
                     "f1": fm[0] in c["ok"], "f3": any(p in c["ok"] for p in fm[:3]),
                     "nofmt": not g, "secs": r.get("secs", 0)})
    return rows

if __name__ == "__main__":
    allc = cases(); sets = {"development (test_A, 28)": [c for c in allc if int(c["id"][1:]) <= 14]}
    if "--heldout" in sys.argv: sets["held-out (test_B, 30)"] = [c for c in allc if int(c["id"][1:]) > 14]
    runs = {k: load(f) for k, f in RUNS.items()}
    L = ["# Prompt experiment: arm G (graph RAG) with three prompts", "",
         "Same model (qwen2.5:7b-instruct), temperature 0, seed 42, same tools, evidence and budget. Only the system prompt changes.",
         "'Graph + G' = the final assistant: the symptom graph boosted by arm G's top 3 (weights 5/3/2), scored like src/fmea/evaluate.py.", ""]
    for sname, C in sets.items():
        L += [f"## {sname}", "", "| Prompt | Cases run | G: right first | G: top 3 | Graph + G: right first | Graph + G: top 3 | No valid answer | Mean time (s) |", "|---|---|---|---|---|---|---|---|"]
        base = {r["id"]: r for r in score(C, runs["plain (thesis)"])}
        tests = []
        for name, run in runs.items():
            R = score(C, run); n = len(R)
            if not n: L.append(f"| {name} | 0 (not run yet) | | | | | | |"); continue
            pc = lambda k: f"{sum(r[k] for r in R)}/{n} ({100*sum(r[k] for r in R)/n:.0f}%)"
            L.append(f"| {name} | {n} | {pc('g1')} | {pc('g3')} | {pc('f1')} | {pc('f3')} | {sum(r['nofmt'] for r in R)} | {sum(r['secs'] for r in R)/n:.0f} |")
            if name != "plain (thesis)":
                common = [r for r in R if r["id"] in base]
                for k, lab in (("g1", "G right first"), ("g3", "G top 3"), ("f1", "Graph+G right first"), ("f3", "Graph+G top 3")):
                    o1, o2, p = mcnemar([r[k] for r in common], [base[r["id"]][k] for r in common])
                    tests.append(f"| {name} vs plain | {lab} | {o1} / {o2} | {p:.3f} |")
        if tests: L += ["", "Paired test (exact McNemar): new prompt right where plain wrong / the reverse.", "", "| Comparison | Measure | New / plain | p |", "|---|---|---|---|"] + tests
        L.append("")
    out = A / "eval/prompt_test.md"; out.write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L)); print("Saved", out)
