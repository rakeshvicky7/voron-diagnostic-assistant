"""M2 gap 1: did the first (mandatory) retrieval return the passage that documents the fault?
Gold = the documents named in the RQ1 coding (evaluation/RQ1_documentation_gap.csv, column 'evidence').
Reproduces the keyword (BM25) half of the hybrid search exactly; the dense half needs nomic-embed-text in Ollama
(run with --hybrid on a machine with Ollama to reproduce the full search)."""
import os, sys, re, csv, json, pathlib, collections
AG = pathlib.Path(__file__).resolve().parents[3] / "agent"      # rag dataset/agent
sys.path.insert(0, str(AG / "src"))
HYB = "--hybrid" in sys.argv
if not HYB: os.environ["EMBED_STUB"] = "1"
from retrieval import HybridIndex
from run_eval import cases
from config import TOP_K, CHAR_BUDGET
OUTD = pathlib.Path(__file__).resolve().parent
chunks = [json.loads(l) for l in open(AG / "data/indexes/chunks_B.jsonl", encoding="utf-8")]
idx = HybridIndex("B", chunks, AG / "data/indexes")
CODE = {r["case"]: r for r in csv.DictReader(open(AG.parent / "voron-diagnostic-assistant-public/thesis/evaluation/RQ1_documentation_gap.csv", encoding="utf-8"))}
C = {c["id"]: c for c in cases()}

def gold(ev):
    files = set(re.findall(r"([\w\-]+\.md)", ev))
    pages = set(int(p) for p in re.findall(r"manual p\.?\s*(\d+)", ev))
    cfg = bool(re.search(r"\bconfig\b", ev, re.I))
    return files, pages, cfg

def hit(passages, files, pages):
    for d in passages:
        base = d["source"].split("/")[-1]
        if base in files: return True
        if d["source"].endswith(".pdf"):
            m = re.match(r"page (\d+)", d.get("section", ""))
            if m and int(m.group(1)) in pages: return True
    return False

def clipped(ps):           # what the model actually saw: top 5, cut at the character budget
    out, n = [], 0
    for d in ps:
        t = f"[{d['source']} | {d['section']}] {d['text']}"
        if n + len(t) > CHAR_BUDGET: out.append(d); break
        out.append(d); n += len(t)
    return out

rows = []; tab = collections.defaultdict(lambda: [0, 0, 0, 0])   # n, gold in corpus, retrieved, config-only
for cid, r in CODE.items():
    files, pages, cfg = gold(r["evidence"])
    in_corpus = bool(files or pages)
    ps = clipped(idx.search(C[cid]["symptom"], TOP_K, mode="hybrid" if HYB else "bm25"))
    h = hit(ps, files, pages) if in_corpus else False
    e2 = r["E2_linked_to_component"]
    t = tab[e2]; t[0] += 1; t[1] += in_corpus; t[2] += h; t[3] += (cfg and not in_corpus)
    rows.append([cid, e2, r["evidence"], int(in_corpus), int(h), " | ".join(f"{d['source'].split('/')[-1]}:{d['section']}" for d in ps)])

mode = "hybrid (BM25 + nomic-embed-text, as in M2)" if HYB else "BM25 keyword half only"
L = [f"Retrieval mode: {mode}; top {TOP_K}, {CHAR_BUDGET} characters", "",
     "| E2 symptom linked to component | Cases | Gold passage is in the M2 corpus | Gold retrieved by the first search | Gold only in the firmware config (not in M2) |",
     "|---|---|---|---|---|"]
for k, lab in [("Y", "Yes (full link)"), ("P", "Partly"), ("N", "No")]:
    n, g, h, c = tab[k]; L.append(f"| {lab} | {n} | {g} | {h} | {c} |")
n, g, h, c = [sum(t[i] for t in tab.values()) for i in range(4)]
L.append(f"| All | {n} | {g} | {h} | {c} |")
print("\n".join(L))
tag = "hybrid" if HYB else "bm25"
(OUTD / f"retrieval_gold_{tag}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
with open(OUTD / f"retrieval_gold_{tag}.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["case", "E2", "evidence", "gold_in_corpus", "gold_retrieved", "retrieved"]); w.writerows(rows)
