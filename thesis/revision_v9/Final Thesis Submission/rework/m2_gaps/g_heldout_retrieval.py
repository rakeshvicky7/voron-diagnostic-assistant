"""Graph RAG (arm G) gap 2: does the graph widen the candidate list on the 101 held-out cases?
No language model. For each held-out report (first report only):
  seeds    = the 5 component cards found by the hybrid search (as in M3 and G)
  upstream = the 3 upstream candidates of G's graph walk (graph_rag.py, unchanged)
Measures how often the confirmed component is reachable (in the seeds, in the upstream list, in either), and compares with the
candidate lists of the held-out study: Qwen3.5 27B analysis-step candidates (81/101) and the failure model's top 3 (57/101).
Also reports the same numbers on the 58 Study 1 cases for reference.

Run on the laptop (Ollama with nomic-embed-text; no language model):
    py -3.12 g_heldout_retrieval.py            full hybrid search, as in the study
    py -3.12 g_heldout_retrieval.py --stub     offline test of the script only (numbers not valid)
Output: g_heldout_hybrid.md / .csv in this folder.
"""
import os, sys, json, csv, pathlib
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]; AG = ROOT / "agent"
STUB = "--stub" in sys.argv
os.environ["STUB"] = "1"                     # fake language model only (never called here)
if STUB: os.environ["EMBED_STUB"] = "1"
else: os.environ.pop("EMBED_STUB", None)
sys.path.insert(0, str(AG / "src"))
import config
if not STUB: config.EMBED_STUB = False
import retrieval
if not STUB: retrieval.EMBED_STUB = False
from retrieval import HybridIndex
from tools import card_text
from graph_rag import FailureGraph
from fmea import evaluate as EV
from run_eval import cases

kg = json.loads((AG / "data/kg/kg.json").read_text(encoding="utf-8"))
cards = [{"id": k, "text": card_text(v)} for k, v in kg.items()]
idx = HybridIndex("C", cards, AG / "data/indexes")
fg = FailureGraph()
SL = json.loads((ROOT / "Final Thesis Submission/rework/step4_coverage/shortlists.json").read_text(encoding="utf-8"))

def trace(text):
    seeds = [d["id"] for d in idx.search(text, 5, mode="hybrid")]
    ups = [u["id"] for u in fg.upstream(seeds)[:3]]
    return seeds, ups

rows, L = [], [f"# Graph RAG candidate lists without a language model ({'STUB test - not valid' if STUB else 'hybrid search as in the study'})", ""]
def block(name, items):
    n = len(items); s = u = e = q = m = un = 0
    for cid, text, prim in items:
        seeds, ups = trace(text)
        ins, inu = prim in seeds, prim in ups
        s += ins; u += inu and not ins; e += ins or inu
        sl = SL.get(cid)
        if sl:
            qq = prim in sl["init"]; mm = prim in sl["M5"][:3]
            q += qq; m += mm; un += (ins or inu or qq or mm)
        rows.append([name, cid, prim, " ".join(seeds), " ".join(ups), int(ins), int(inu)])
    L.append(f"## {name} ({n} cases)")
    L.append(f"- confirmed component among the 5 seed cards: {s}")
    L.append(f"- found only among the 3 upstream candidates: {u}")
    L.append(f"- reachable by graph RAG (seeds or upstream, 8 parts): {e}")
    if name.startswith("Held-out"):
        L.append(f"- for comparison: Qwen3.5 27B analysis candidates {q}; failure model top 3 {m}; union of all three lists {un}")
    L.append("")
S = EV.load()
held = [(c[0], c[1], c[3]) for s, v in S.items() if s not in ("practice", "test_A") for c in v]
block("Held-out", held)
gt = {c["id"]: (c["symptom"], c["primary"]) for c in cases()}
block("Study 1", [(k, v[0], v[1]) for k, v in gt.items()])
L.append("Note: 4 held-out confirmed components (DC wiring 2, bed thermal fuse, mains input) have no card or graph node, so they cannot be reached by G.")
out = HERE / ("g_heldout_stub.md" if STUB else "g_heldout_hybrid.md")
out.write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L))
with open(out.with_suffix(".csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["set", "case", "confirmed", "seeds", "upstream", "in_seeds", "in_upstream"]); w.writerows(rows)
print(f"Done. Send me {out.name}")
