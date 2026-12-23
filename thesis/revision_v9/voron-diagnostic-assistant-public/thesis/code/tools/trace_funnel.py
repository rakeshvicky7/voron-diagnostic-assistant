"""Where does arm R go wrong? Reads the saved model answers (no model calls) and follows every case through the three steps.

For each case, with the correct parts (primary + accepted):
  analyse    was a correct part among the candidate failure modes at all? did the model wrongly list it as 'already replaced'?
  check      rank of the correct part after scoring; the score it gave the correct mode vs the winner
  critique   rank after self-critique: fixed (wrong -> right first), broke (right -> wrong), moved, unchanged
Error type of every case that is not right first:
  1 never considered      correct part not among the candidates   (split: symptom graph also misses it -> knowledge gap;
                                                                   graph finds it -> the model did not recall it)
  2 considered, ranked too low by the check step (and the critique did not fix it)
  3 right after the check, moved down by the self-critique
Run:  py -3.12 tools\\trace_funnel.py held [--model qwen2.5:32b-instruct] [--cache path\\orchestrator_cache.json] [--no-pack]
      -> eval/trace_funnel_<set>[_nopack].md and .csv
"""
import os, sys, json, csv, hashlib, pathlib, collections
args = sys.argv[1:]
def opt(name, default):
    return args[args.index(name) + 1] if name in args else default
os.environ["LLM_MODEL"] = opt("--model", "qwen2.5:32b-instruct"); os.environ.setdefault("STUB", "1"); os.environ["FMEA_NO_LEARN"] = "1"
if "--no-pack" in args: os.environ["R_PACK"] = "none"
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import engine as E, evaluate as EV, reasoner as R, orchestrator as O, knowledge as K

SETS = {"dev": ("practice", "test_A"), "held": ("test_B", "test_C", "test_D", "test_E", "test_F", "test_G", "test_H")}
name = next((a for a in args if a in SETS), "held"); TAG = "_nopack" if "--no-pack" in args else ""
CACHE = json.loads(pathlib.Path(opt("--cache", A / "eval/orchestrator_cache.json")).read_text(encoding="utf-8"))
MNAME = {m["id"]: m["name"] for m in K.M}

class Missing(Exception): pass
def cached_ask(system, user, schema=None, max_tokens=500, ctx=8192):
    k = hashlib.md5((O.MODEL + system + "\n" + user).encode()).hexdigest()
    if k not in CACHE: raise Missing()
    return CACHE[k]
O.ask = cached_ask

def prank(modes, ok):
    parts = R.parts_from(modes)
    return next((i + 1 for i, p in enumerate(parts) if p in ok), None)

rows, missing = [], 0
S = EV.load()
for s in SETS[name]:
    for cid, text, ok, prim in S[s]:
        try: r = R.reason(text)
        except Missing: missing += 1; continue
        st = r["steps"]; a = st.get("analyse", {}); b = st.get("check", {}); c = st.get("critique", {})
        cands = [x.get("mode") for x in a.get("candidates", []) if x.get("mode") in R.MODE_PART]
        rank_check = [m for m in b.get("ranking", []) if m in R.MODE_PART] or cands
        final = r["ranked_modes"]
        rc, rf = prank(cands, ok), prank(rank_check, ok)
        rfin = next((i + 1 for i, p in enumerate(r["ranked_parts"]) if p in ok), None) if r["ok"] else None
        scores = {x.get("mode"): x.get("score") for x in b.get("checks", [])}
        ok_modes = [m for m in cands if R.MODE_PART[m] in ok]
        g = [p for p, _ in E.rank_text(text, 5)]; grank = next((i + 1 for i, p in enumerate(g) if p in ok), None)
        if rfin == 1: etype = "right first"
        elif rc is None: etype = "1 never considered (graph also misses)" if not (grank and grank <= 3) else "1 never considered (graph has it)"
        elif rf == 1: etype = "3 moved down by self-critique"
        else: etype = "2 ranked too low by check"
        crit = ("fixed" if rf != 1 and rfin == 1 else "broke" if rf == 1 and rfin != 1 else
                "moved" if rf != rfin else "unchanged")
        rows.append({"id": cid, "set": s, "answer": prim, "type": etype, "cand_rank": rc, "check_rank": rf, "final_rank": rfin,
                     "graph_rank": grank, "critique": crit, "n_obs": len(a.get("observations", [])),
                     "replaced_wrongly": bool(set(a.get("already_replaced", [])) & ok),
                     "score_correct": max((scores.get(m) or 0 for m in ok_modes), default=""),
                     "score_top": scores.get(rank_check[0]) if rank_check else "",
                     "top_mode": final[0] if final else "", "correct_modes": " ".join(ok_modes),
                     "critique_problem": (c.get("problem") or "")[:200], "observations": " | ".join(a.get("observations", []))[:400]})

n = len(rows); cnt = collections.Counter(r["type"] for r in rows); f = lambda k: f"{k}/{n} ({100 * k / n:.0f} %)" if n else "-"
L = [f"# Where arm R goes wrong ({name}{', no knowledge pack' if TAG else ''}, model {O.MODEL})", "",
     f"{n} cases traced from the saved answers ({missing} without saved answers). No model calls; the trace is the model's stated "
     "reasoning (written steps), which need not be its exact internal computation.", "",
     "## Funnel", "", "| Stage | Cases |", "|---|---|",
     f"| A correct part among the candidates (step 1) | {f(sum(r['cand_rank'] is not None for r in rows))} |",
     f"| B correct part first after the check (step 2) | {f(sum(r['check_rank'] == 1 for r in rows))} |",
     f"| C correct part first after the self-critique (final) | {f(sum(r['final_rank'] == 1 for r in rows))} |",
     f"| Correct part in the final top 3 | {f(sum(bool(r['final_rank'] and r['final_rank'] <= 3) for r in rows))} |", "",
     "## Error types (cases not right first)", "", "| Type | Cases |", "|---|---|"]
L += [f"| {k} | {v} |" for k, v in sorted(cnt.items()) if k != "right first"]
cc = collections.Counter(r["critique"] for r in rows)
L += ["", "## What the self-critique did", "", "| Effect | Cases |", "|---|---|"] + [f"| {k} | {cc.get(k, 0)} |" for k in ("fixed", "broke", "moved", "unchanged")]
L += ["", "## Other signals", "",
      f"- Model listed a correct part as 'already replaced' (and so pushed it down): {sum(r['replaced_wrongly'] for r in rows)} cases.",
      f"- Observations extracted per message: mean {sum(r['n_obs'] for r in rows) / max(n, 1):.1f}."]
for typ in sorted(k for k in cnt if k != "right first"):
    ex = [r for r in rows if r["type"] == typ][:3]
    L += ["", f"### Examples: {typ}", ""]
    for r in ex:
        L.append(f"- **{r['id']}** answer {r['answer']}; model's first: {MNAME.get(r['top_mode'], r['top_mode'])} "
                 f"(ranks: candidates {r['cand_rank']}, check {r['check_rank']}, final {r['final_rank']}, graph {r['graph_rank']}). "
                 f"Observations: {r['observations'][:220]}")
(A / f"eval/trace_funnel_{name}{TAG}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
if rows:
    with open(A / f"eval/trace_funnel_{name}{TAG}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, list(rows[0])); w.writeheader(); w.writerows(rows)
print("\n".join(L))
