"""Test of the LLM-guided assistant (fmea/orchestrator.py) on the FIRST message of each case.

Compares, on the same cases:
  graph       the symptom graph alone (word reading), as in the thesis
  rules       the new flow without a language model: rule-based 'already replaced' + self-check
  llm         the new flow with Qwen: understanding by meaning + 'already replaced' + review and self-check
Measures right part first / within two checks / top 3, how often the assistant said it was confident and was right,
how often it asked for more information, revisions by the self-check, and model readings rejected for lack of evidence.

Sets:  dev  = practice + test_A (development cases)
       H    = batch H. It was already used ONCE (26 Nov) for the knowledge rules, so results on it are a second look,
              not an independent test: report them as such.
Run in the agent folder (Ollama running, or PROVIDER=openai):   py -3.12 tools\\test_orchestrator.py dev H
Writes eval/orchestrator_test.md
"""
import os, sys, json, pathlib, collections
os.environ.setdefault("STUB", "1"); os.environ["FMEA_NO_LEARN"] = "1"
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import engine as E, evaluate as EV, orchestrator as O
SETS = {"dev": ("practice", "test_A"), "H": ("test_H",), "old_heldout": ("test_B", "test_C", "test_D", "test_E", "test_F", "test_G")}
want = [a for a in sys.argv[1:] if a in SETS] or ["dev"]
S = EV.load()

def rank_of(parts, ok):
    return next((i + 1 for i, p in enumerate(parts) if p in ok), None)

L = ["# LLM-guided assistant: first-message test", "", f"Model: {O.MODEL}. 'confident & right' = the assistant claimed a diagnosis and its first part was correct.", ""]
for name in want:
    rows = [r for s in SETS[name] for r in S[s]]
    agg = {k: collections.Counter() for k in ("graph", "rules", "llm")}; extra = collections.Counter(); per = []
    for cid, text, ok, prim in rows:
        g = list(E.Session(text).state()[1])[:3]
        r0 = O.turn(O.new_session(), message=text, use_model=False, skip_intent=True)
        r1 = O.turn(O.new_session(), message=text, use_model=True, skip_intent=True)
        line = {"id": cid}
        for k, parts, rr in (("graph", g, None), ("rules", [t["part"] for t in r0.get("ranked", [])], r0), ("llm", [t["part"] for t in r1.get("ranked", [])], r1)):
            rk = rank_of(parts, ok); a = agg[k]; a["n"] += 1; a["t1"] += rk == 1; a["t2"] += bool(rk and rk <= 2); a["t3"] += bool(rk and rk <= 3)
            if rr is not None:
                a["confident"] += rr.get("type") == "diagnosis"; a["confident_right"] += rr.get("type") == "diagnosis" and rk == 1
                a["need_more"] += rr.get("type") == "need_more"; a["revised"] += bool(rr.get("notes", {}).get("revised"))
                a["ruled_out_used"] += bool(rr.get("notes", {}).get("ruled_out"))
            line[k] = rk or "-"
        extra["rejected"] += r1.get("notes", {}).get("rejected", 0); extra["model"] += r1.get("notes", {}).get("by") == "model"
        per.append(line); print(name, cid, line)
    n = agg["graph"]["n"]
    L += [f"## {name} ({n} cases)", "", "| Version | Right first | Within 2 | Top 3 | Said 'confident' | Confident & right | Asked for more | Self-check revised | Used 'already replaced' |", "|---|---|---|---|---|---|---|---|---|"]
    for k, lab in (("graph", "Symptom graph alone (thesis)"), ("rules", "New flow, no language model"), ("llm", "New flow with Qwen")):
        a = agg[k]; f = lambda x: f"{a[x]}/{n} ({100 * a[x] / max(1, n):.0f} %)"
        L.append(f"| {lab} | {f('t1')} | {f('t2')} | {f('t3')} | " + (" | ".join([str(a['confident']), f"{a['confident_right']}/{a['confident'] or 0}", str(a['need_more']), str(a['revised']), str(a['ruled_out_used'])]) if k != "graph" else "- | - | - | - | -") + " |")
    L += ["", f"Model answered for {extra['model']}/{n} cases; {extra['rejected']} model readings were rejected (not supported by the words).", "",
          "| Case | Graph rank | Rules rank | Qwen rank |", "|---|---|---|---|"] + [f"| {p['id']} | {p['graph']} | {p['rules']} | {p['llm']} |" for p in per] + [""]
    if name == "H": L.insert(len(L) - len(per) - 4, "Note: batch H was already run once for the knowledge rules; this is a second look, not an independent test.")
(A / "eval/orchestrator_test.md").write_text("\n".join(L) + "\n", encoding="utf-8"); print("Saved eval/orchestrator_test.md")
