"""Score the thread-facts test: first report alone (G1) vs first report + later thread facts (H1), same model, same cases.
    python tools/facts_score.py nemotron_ultra        (also gemini_lite)
Protocol: eval/thread_facts_test/protocol.md"""
import sys, json, csv, re, pathlib
from math import comb
A = pathlib.Path(__file__).resolve().parents[1]
D = A / "eval" / sys.argv[1]
def load(p): return {json.loads(l)["id"]: json.loads(l) for l in open(p, encoding="utf-8")} if p.exists() else {}
G1, H1 = load(D / "steps_G1.jsonl"), load(D / "steps_H1.jsonl")
F = {k: v["facts"] for k, v in json.load(open(A / "eval/thread_facts/all_facts.json", encoding="utf-8")).items() if v.get("facts")}
ev = {r["id"]: r["evidence_status"] for r in csv.DictReader(open(A / "eval/cause_coding/case_evidence_coding.csv", encoding="utf-8"))}
MI = set("C16 C19 C20 C21 C24 R17 R20 R21 R25 H07 H11 H12 H14 H15 H18 H19 H20 H25 H29 H31 H32 H39 H41 H46 H49 H56 H59 H61 H62 H68".split())
# leak screen, fixed before the run: a fact that reports a successful fix ("no longer", "now works", "solved", ...)
POS = re.compile(r"(?i)(no longer|now works|works now|working now|works fine now|works again|fixed (it|the problem|the issue)|"
                 r"(problem|issue) (is|was) (gone|solved|fixed)|solved|resolved|that was it|was the (cause|problem|culprit)|turned out)")
NEG = re.compile(r"(?i)(did not|didn't|does not|doesn't|not fix|no improvement|without success|came back|still)")
leak = {k for k, fs in F.items() if any(POS.search(f) and not NEG.search(f) for f in fs)}
ids = sorted(i for i in H1 if i in G1)
def top(r, k, acc=False): return any(p == r["primary"] or (acc and p in r["ok"]) for p in r["parts"][:k])
def mcn(b, c):
    n = b + c; return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
def row(name, sub):
    out = [name, len(sub)]
    for k, acc in ((1, False), (1, True), (3, False)):
        a = sum(top(G1[i], k, acc) for i in sub); b = sum(top(H1[i], k, acc) for i in sub)
        g = sum(top(H1[i], k, acc) and not top(G1[i], k, acc) for i in sub); l = sum(top(G1[i], k, acc) and not top(H1[i], k, acc) for i in sub)
        out.append(f"{a} → {b} (+{g}/−{l}, p = {mcn(g, l):.3f})")
    return "| " + " | ".join(map(str, out)) + " |"
model = next(iter(H1.values()))["model"] if H1 else "?"
L = [f"# Thread-facts test: {sys.argv[1]} (model {model})", "",
     f"H1 answered {len(H1)} of {len(F)} cases with facts; paired with G1 on {len(ids)}. Leak screen flags {len(leak)} cases: {' '.join(sorted(leak))}", "",
     "| Subset | n | Exact first: report → + facts | Accepted first | Exact top 3 |", "|---|---|---|---|---|",
     row("all with facts", ids), row("held-out (excl. test_H)", [i for i in ids if H1[i]["set"] != "test_H"]),
     row("test_H", [i for i in ids if H1[i]["set"] == "test_H"]),
     row("Qwen miss coded missing information", [i for i in ids if i in MI]),
     row("evidence status M", [i for i in ids if ev.get(i) == "M"]), row("evidence status E", [i for i in ids if ev.get(i) == "E"]),
     row("leak screen removed", [i for i in ids if i not in leak])]
miss = [i for i in ids if H1[i]["parts"][:1] != [H1[i]["primary"]]]
L += ["", f"Still wrong first with the facts: {len(miss)} cases. Part ranked first instead (id: labelled → answer):", "",
      ", ".join(f"{i}: {H1[i]['primary']} → {(H1[i]['parts'] or ['none'])[0]}" for i in miss)]
txt = "\n".join(L) + "\n"; (D / "results_facts.md").write_text(txt, encoding="utf-8"); print(txt)
