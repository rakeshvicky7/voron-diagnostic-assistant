"""Questioning loop for arm R (method 1 of eval/error_analysis_R/report.md).

R reasons (steps 1-3) -> asks the ONE question that best separates its top candidates -> a simulated user answers ->
the question and answer are added to the message -> R reasons again. Up to --turns questions, or until R says the
information is enough.

Simulated user: the same language model, told to answer ONLY from the facts of the case (practice cases: their 'facts';
held-out real cases: the forum-thread facts in eval/thread_facts/all_facts.json). The facts never contain the fix.
If the facts do not answer the question, the user says "I don't know".

    python tools/r_loop.py practice [--turns 3]     development (15 practice cases, facts available)
    python tools/r_loop.py held     [--turns 3]     real held-out cases with thread facts (87), only after the method is frozen
Writes eval/r_loop_<set>.md, .csv and eval/r_loop_<set>_dialogues.jsonl
"""
import os, sys, json, csv, time, pathlib
os.environ.setdefault("STUB", "1"); os.environ["FMEA_NO_LEARN"] = "1"
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import engine as E, evaluate as EV, reasoner as R, orchestrator as O

args = sys.argv[1:]
SET = "held" if "held" in args else "practice"
TURNS = int(args[args.index("--turns") + 1]) if "--turns" in args else 3
TAG = os.environ.get("R_TAG", "")

USER = ("You are the owner of a 3D printer that has a problem. You know ONLY the facts listed below about your printer and what "
        "happened. Answer the technician's question in one or two short sentences, in plain words, using only these facts. "
        "If the facts do not clearly answer the question, answer exactly: I don't know. Never guess, never name a cause or a "
        "fix, never add facts that are not listed. Return JSON {\"answer\": \"...\"}.")
U_SCHEMA = {"type": "object", "required": ["answer"], "properties": {"answer": {"type": "string"}}}


def facts_of(case_id):
    if SET == "practice":
        P = {p["id"]: p for p in json.loads((A / "data/practice_cases.json").read_text(encoding="utf-8"))}
        f = P[case_id].get("facts", {}); m = P[case_id].get("measurements", {})
        return [f"{k.replace('_', ' ')}: {v}" for k, v in f.items()] + [f"measured {k}: {v}" for k, v in m.items()]
    F = json.loads((A / "eval/thread_facts/all_facts.json").read_text(encoding="utf-8"))
    return F.get(case_id, {}).get("facts", [])


def ask_user(question, facts):
    r = O.ask(USER, json.dumps({"facts": facts, "question": question}, ensure_ascii=False), U_SCHEMA, 120, 4096)
    return (r.get("answer") or "I don't know").strip()


def question_of(r):
    st = r.get("steps", {})
    return (st.get("check", {}) or {}).get("separating_question") or (st.get("analyse", {}) or {}).get("question_if_unclear") or ""


def rank(parts, ok): return next((i + 1 for i, p in enumerate(parts) if p in ok), None)


S = EV.load()
cases = S["practice"] if SET == "practice" else [c for s in ("test_B", "test_C", "test_D", "test_E", "test_F", "test_G", "test_H") for c in S[s]]
if SET == "held":
    F = json.loads((A / "eval/thread_facts/all_facts.json").read_text(encoding="utf-8"))
    cases = [c for c in cases if F.get(c[0], {}).get("facts")]
if "--max" in args: cases = cases[:int(args[args.index("--max") + 1])]   # fixed rule: the first N cases in set order

rows = []; t0 = time.time(); dlg = open(A / f"eval/r_loop_{SET}{TAG}_dialogues.jsonl", "w", encoding="utf-8")
for cid, text, ok, prim in cases:
    facts = facts_of(cid); msg = text; gtext = text; turns = []; row = {"id": cid, "answer": prim}
    for t in range(TURNS + 1):
        r = R.reason(msg)
        parts = r["ranked_parts"] if r["ok"] else []
        gR = [p for p, _ in E.rank_text(gtext, 5, parts[:3] or None)]   # the graph reads only the owner's words, not the technician's questions
        row[f"R_{t}"] = rank(parts, ok); row[f"gR_{t}"] = rank(gR, ok)
        enough = (r.get("steps", {}).get("analyse", {}) or {}).get("enough_information") is True
        turns.append({"turn": t, "top3": parts[:3], "enough": enough})
        if t == TURNS or enough:
            for k in range(t + 1, TURNS + 1): row[f"R_{k}"] = row[f"R_{t}"]; row[f"gR_{k}"] = row[f"gR_{t}"]
            break
        q = question_of(r)
        if not q:
            for k in range(t + 1, TURNS + 1): row[f"R_{k}"] = row[f"R_{t}"]; row[f"gR_{k}"] = row[f"gR_{t}"]
            break
        a = ask_user(q, facts); turns[-1].update({"question": q, "user_answer": a})
        msg = msg + f"\nTechnician asked: {q}\nOwner answered: {a}"
        if not a.lower().startswith("i don"): gtext = gtext + "\n" + a
    row["questions"] = sum(1 for x in turns if "question" in x)
    row["dont_know"] = sum(1 for x in turns if x.get("user_answer", "").lower().startswith("i don"))
    rows.append(row); dlg.write(json.dumps({"id": cid, "answer": sorted(ok), "opener": text, "turns": turns}, ensure_ascii=False) + "\n"); dlg.flush()
    print(cid, {k: row[k] for k in row if k.startswith(("R_", "gR_"))}, f"{round(time.time() - t0)} s", flush=True)

n = len(rows)
def cnt(k, top=1): return sum(1 for r in rows if r[k] and r[k] <= top)
L = [f"# Arm R with a questioning loop ({SET}, {n} cases, up to {TURNS} questions)", "",
     f"Model: {O.MODEL}; simulated user answers only from the case facts. Mean questions asked: {sum(r['questions'] for r in rows) / n:.1f}; "
     f"'I don't know' answers: {sum(r['dont_know'] for r in rows)}. Time {round((time.time() - t0) / 60)} min.", "",
     "| After questions | R right first | R top 3 | graph+R right first | graph+R top 3 |", "|---|---|---|---|---|"]
for t in range(TURNS + 1):
    L.append(f"| {t} | {cnt(f'R_{t}')}/{n} | {cnt(f'R_{t}', 3)}/{n} | {cnt(f'gR_{t}')}/{n} | {cnt(f'gR_{t}', 3)}/{n} |")
(A / f"eval/r_loop_{SET}{TAG}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
with open(A / f"eval/r_loop_{SET}{TAG}.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, list(rows[0])); w.writeheader(); w.writerows(rows)
print("\n".join(L))
