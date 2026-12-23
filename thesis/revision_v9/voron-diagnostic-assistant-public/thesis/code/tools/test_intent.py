"""Step 2 test: the intent check (language model) vs the old rules, on (a) tricky probe messages written BEFORE the run
(tools/intent_probes.json) and (b) all 43 development fault descriptions, which must all stay 'problem' (a blocked real fault is the worst error).
Needs Ollama (or PROVIDER=openai). Run in the agent folder:   py -3.12 tools\\test_intent.py
Writes eval/intent_test.md. Batch H is not used here."""
import os, sys, json, pathlib, collections
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
os.environ.setdefault("STUB", "1")      # the diagnosis engine itself stays without a model; only the intent check calls it
from fmea import intent as I, evaluate as EV
probes = json.loads((A / "tools/intent_probes.json").read_text(encoding="utf-8"))
dev = [{"text": t, "expected": "problem", "id": cid} for s in ("practice", "test_A") for cid, t, ok, p in EV.load()[s]]
L = ["# Intent check: language model vs the old rules", "", f"Model: {I.MODEL}. Probes written before the run.", ""]
def score(rows, name):
    out = []; model_ok = rules_ok = 0; conf = collections.Counter(); blocked_m = blocked_r = 0; src = collections.Counter()
    for r in rows:
        m, s = I.classify(r["text"]); ru = I.classify_rules(r["text"]); src[s] += 1
        model_ok += m == r["expected"]; rules_ok += ru == r["expected"]; conf[(r["expected"], m)] += 1
        if r["expected"] == "problem": blocked_m += m != "problem"; blocked_r += ru != "problem"
        out.append(f"| {r['text'][:80]} | {r['expected']} | {m} | {ru} |"); print(f"  {r['expected']:13s} model={m:13s} rules={ru:13s} {r['text'][:70]}")
    n = len(rows); probs = sum(r["expected"] == "problem" for r in rows)
    L.extend([f"## {name} ({n} messages)", "", "| | Language model | Old rules |", "|---|---|---|",
              f"| Correct intent | {model_ok}/{n} | {rules_ok}/{n} |", f"| Real problems wrongly blocked | {blocked_m}/{probs} | {blocked_r}/{probs} |", "",
              f"Answers from: {dict(src)}", "", "| Message | Expected | Model | Rules |", "|---|---|---|---|"] + out + [""])
print("Probes:"); score(probes, "Tricky probe messages")
print("Development fault descriptions:"); score(dev, "Development fault descriptions (all must stay 'problem')")
(A / "eval/intent_test.md").write_text("\n".join(L) + "\n", encoding="utf-8"); print("Saved eval/intent_test.md")
