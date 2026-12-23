"""M3 gap 3: how far does retrieval ALONE get, without the language model?
Ranks the 28 component cards by the same hybrid search used in M3 (BM25 + nomic-embed-text, reciprocal rank fusion) with the
report as query, and scores the top 3 / first card as the answer. Compares with the stored M1 and M3 answers.
Also reruns the M2 gold-document check with the full hybrid search.

Run on the laptop (needs Ollama with the embedding model, no language model):
    ollama pull nomic-embed-text
    py -3.12 m3_retrieval_only.py            (full hybrid search, as in the study)
    py -3.12 m3_retrieval_only.py --stub     (offline test of the script only; numbers not valid)
Output: retrieval_only_hybrid.md (and .csv) in this folder.
"""
import os, sys, json, csv, pathlib, collections, subprocess
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]                      # ...\rag dataset
AG = ROOT / "agent"
STUB = "--stub" in sys.argv
if STUB: os.environ["EMBED_STUB"] = "1"
sys.path.insert(0, str(AG / "src"))
from tools import card_text                  # the exact card text used in M3
from retrieval import HybridIndex, embed
from run_eval import cases
import numpy as np

PUB = ROOT / "voron-diagnostic-assistant-public" / "thesis"
GT = {r["case_id"]: r["gt_primary"] for r in csv.DictReader(open(PUB / "evaluation/ground_truth.csv", encoding="utf-8"), delimiter=";")}
C = {c["id"]: c for c in cases()}
X = {}
for l in open(PUB / "results/results_raw.jsonl", encoding="utf-8"):
    x = json.loads(l); X[(x["arm"], x["case"])] = x["pred"]
kg = json.loads((AG / "data/kg/kg.json").read_text(encoding="utf-8"))

# check that today's embeddings match the ones stored in October (same model version)
if not STUB:
    cards = [{"id": k, "text": card_text(v)} for k, v in kg.items()]
    stored = AG / "data/indexes/emb_C_nomic-embed-text.npy"
    if stored.exists():
        E = np.load(stored); e = np.array(embed([cards[0]["text"]])[0])
        cos = float(E[0] @ e / (np.linalg.norm(E[0]) * np.linalg.norm(e)))
        print(f"embedding check (stored vs now, card 1): cosine {cos:.4f}" + ("" if cos > 0.99 else "  <-- model version differs; report this"))

L = [f"# Retrieval alone vs M3 ({'STUB test - not valid' if STUB else 'hybrid search as in the study'})", "",
     "| Ranking | Top 3 (58) | First (58) | Real top 3 (30) | Constructed top 3 (28) |", "|---|---|---|---|---|"]
rows = []
def score(name, rank):
    t3 = sum(GT[c] in rank[c][:3] for c in GT); t1 = sum(rank[c][:1] == [GT[c]] for c in GT)
    re = sum(GT[c] in rank[c][:3] for c in GT if "Real" in C[c]["type"]); co = sum(GT[c] in rank[c][:3] for c in GT if "Constructed" in C[c]["type"])
    L.append(f"| {name} | {t3} | {t1} | {re} | {co} |")
for label, tag, nofm in [("Cards, full (as M3)", "C", False), ("Cards without failure modes (as CN)", "CN", True)]:
    cards = [{"id": k, "text": card_text(v, no_fm=nofm)} for k, v in kg.items()]
    idx = HybridIndex(tag, cards, AG / "data/indexes")
    rank = {c: [d["id"] for d in idx.search(C[c]["symptom"], 28, mode="hybrid")] for c in GT}
    score(f"Retrieval only: {label}", rank)
    for c in GT: rows.append([label, c, GT[c], " ".join(rank[c][:5])])
    if tag == "C":
        cov = sum(GT[c] in rank[c][:5] for c in GT)
        tab = collections.defaultdict(lambda: [0, 0, 0])
        for c in GT:
            h = GT[c] in rank[c][:5]; t = tab[h]; t[0] += 1; t[1] += GT[c] in X[("A", c)][:3]; t[2] += GT[c] in X[("C", c)][:3]
        cov_lines = [f"Confirmed card among the 5 retrieved: {cov} of 58",
                     f"- retrieved: {tab[True][0]} cases, M1 {tab[True][1]}, M3 {tab[True][2]}",
                     f"- not retrieved: {tab[False][0]} cases, M1 {tab[False][1]}, M3 {tab[False][2]}"]
score("M1 no documentation (stored answers)", {c: X[("A", c)] for c in GT})
score("M3 cards with Qwen2.5 7B (stored answers)", {c: X[("C", c)] for c in GT})
L += [""] + cov_lines
out = HERE / ("retrieval_only_stub.md" if STUB else "retrieval_only_hybrid.md")
out.write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L))
with open(out.with_suffix(".csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["ranking", "case", "confirmed", "top5"]); w.writerows(rows)
# M2 gold-document check with the same hybrid search
print("\nM2 gold-document check:")
subprocess.run([sys.executable, str(HERE / "m2_retrieval_gold.py")] + ([] if STUB else ["--hybrid"]), check=False)
print(f"\nDone. Send me {out.name} and retrieval_gold_{'bm25' if STUB else 'hybrid'}.md")
