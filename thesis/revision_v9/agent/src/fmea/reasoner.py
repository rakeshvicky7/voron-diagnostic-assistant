"""Arm R: the language model reasons about the fault itself, with the WHOLE printer knowledge in its context.

The model (Qwen 2.5 7B) reads data/knowledge_pack.txt (all 31 parts, functions, locations, connections, correct values,
67 failure modes with symptoms and checks: about 14,000 tokens) in every call, and then works like a technician:
  1. ANALYSE   Is the message enough? What is it about, where in the machine? Which observations exactly?
               Which parts were already replaced? Which failure modes could physically cause exactly this, and how
               (mechanism)? Which observations does each explain or not explain?
  2. CHECK     For each candidate: is it physically / mechanically / electrically possible here? Does it contradict
               anything the person said (e.g. part already replaced)? Score and rank. A question that would separate the
               top two.
  3. CRITIQUE  Is the ranking consistent with every observation? If not: what is wrong, and a revised ranking.
No word matching and no symptom-graph calculation are used: this tests the model's own reasoning with full knowledge.
All model answers are cached (eval/orchestrator_cache.json via orchestrator.ask).
"""
import json, pathlib
try:
    from . import knowledge as K, orchestrator as O
except ImportError:
    import knowledge as K, orchestrator as O

A = pathlib.Path(__file__).resolve().parents[2]
PACK_FILE = A / "data" / "knowledge_pack.txt"
CTX = 20480 if __import__("os").environ.get("R_PACK", "full") != "none" else 8192
MODES = [m["id"] for m in K.M]; MODE_PART = {m["id"]: m["part"] for m in K.M}
PARTS = sorted({m["part"] for m in K.M})


import os
NO_PACK = os.environ.get("R_PACK", "full") == "none"     # contamination check: the model's own knowledge only


def vocabulary():
    """Answer vocabulary only (no symptoms, connections, values or checks): part ids/names and failure-mode ids/names."""
    L = ["VORON 0.2r1 3D PRINTER: ANSWER VOCABULARY ONLY", "Parts:"]
    L += [f"  {p}" for p in PARTS]
    L += ["Failure modes (id: name, part):"] + [f"  {m['id']}: {m['name']} ({m['part']})" for m in K.M]
    return "\n".join(L)


def system():
    if NO_PACK:
        return (vocabulary() + "\n\nYou are a senior Voron 0.2 technician. Use your own knowledge of 3D printers and engineering "
                "(mechanics, electronics, heat, firmware). Reason carefully and physically. Use only failure mode ids and part ids listed above.")
    return (PACK_FILE.read_text(encoding="utf-8") + "\n\nYou are a senior Voron 0.2 technician. You know the printer through the "
            "knowledge above and through your own engineering knowledge (mechanics, electronics, heat, firmware). Reason carefully "
            "and physically. Use only failure mode ids and part ids that appear above.")


ANALYSE = """STEP 1 - ANALYSE the technician's message below.
- enough_information: can a likely cause be found from this message alone?
- topic: what is the message about, in a few words; subsystem: where in the machine.
- observations: each separate thing the person observed (what, when, since when, what changed, error messages).
- already_replaced: parts the person says they replaced or checked WITHOUT the problem going away.
- candidates: 3 to 6 failure modes (ids from the knowledge) that could PHYSICALLY cause exactly these observations.
  For each: mechanism (how the fault leads to what was observed, step by step), explains (observations it explains),
  does_not_explain (observations it cannot explain).
- question_if_unclear: the one question you would ask the person if information is missing.
Message: """

CHECK = """STEP 2 - CHECK and RANK. Below are the observations and your candidate causes from step 1.
For each candidate decide: plausible (is it physically/mechanically/electrically possible on a Voron 0.2 for these
observations?), contradictions (anything the person said that speaks against it, e.g. the part was already replaced),
score from 0 (impossible) to 10 (explains everything, contradicts nothing). Then give ranking: failure mode ids, most
likely first (at most 5), and separating_question: the question that best separates the first two.
"""

CRITIQUE = """STEP 3 - SELF-CRITIQUE. Below are the person's message, the observations and your ranking with reasons.
Is the ranking consistent with EVERY observation and with physics? Is the first cause really more likely than the second?
Did you miss a common cause (one part or setting that explains several observations at once, e.g. a shared cable,
power supply, controller board, or the configuration)? Answer consistent (true/false), problem (what is wrong, or
"none"), and revised_ranking (failure mode ids, most likely first, at most 5; the same as before if consistent).
"""

def _s(t): return {"type": "string"} if t is None else {"type": "string", "enum": t}
S1 = {"type": "object", "required": ["enough_information", "topic", "subsystem", "observations", "already_replaced", "candidates", "question_if_unclear"],
      "properties": {"enough_information": {"type": "boolean"}, "topic": _s(None), "subsystem": _s(None),
                     "observations": {"type": "array", "maxItems": 8, "items": _s(None)},
                     "already_replaced": {"type": "array", "maxItems": 6, "items": _s(PARTS)},
                     "candidates": {"type": "array", "minItems": 3, "maxItems": 6, "items": {"type": "object",
                         "required": ["mode", "mechanism", "explains", "does_not_explain"],
                         "properties": {"mode": _s(MODES), "mechanism": _s(None), "explains": {"type": "array", "items": _s(None)},
                                        "does_not_explain": {"type": "array", "items": _s(None)}}}},
                     "question_if_unclear": _s(None)}}
S2 = {"type": "object", "required": ["checks", "ranking", "separating_question"], "properties": {
      "checks": {"type": "array", "maxItems": 6, "items": {"type": "object", "required": ["mode", "plausible", "contradictions", "score"],
                 "properties": {"mode": _s(MODES), "plausible": {"type": "boolean"}, "contradictions": _s(None), "score": {"type": "integer"}}}},
      "ranking": {"type": "array", "minItems": 1, "maxItems": 5, "items": _s(MODES)}, "separating_question": _s(None)}}
S3 = {"type": "object", "required": ["consistent", "problem", "revised_ranking"], "properties": {
      "consistent": {"type": "boolean"}, "problem": _s(None), "revised_ranking": {"type": "array", "minItems": 1, "maxItems": 5, "items": _s(MODES)}}}


# ---------------------------------------------------------------- fixes from the error analysis (eval/error_analysis_R)
# Switched by settings; the defaults (R_FACTS=0, R_CRITIQUE=self) give exactly the thesis version.
#   R_FACTS=1         step 1 must quote the message for every observation and every 'already replaced' part; facts whose
#                     quote is not in the message are dropped (fixes 'model thinks the part was already replaced').
#   R_CRITIQUE=graph  step 3 is not the model judging itself: the symptom graph (FMEA) reports, for the top candidates, which
#                     recognised symptoms each explains and the graph's own top parts; the model revises with this feedback.
#   R_CRITIQUE=none   no step 3 (ranking after the check).
FACTS = os.environ.get("R_FACTS", "0") == "1"
CRIT = os.environ.get("R_CRITIQUE", "self")

FACTS_RULE = ("\nFor EVERY observation and EVERY already replaced part give a short exact quote from the message that shows it. "
              "Only list a part as already replaced if the person clearly says they replaced or checked THAT part and the problem stayed.")
S1F = json.loads(json.dumps(S1))
S1F["properties"]["observations"] = {"type": "array", "maxItems": 8, "items": {"type": "object", "required": ["fact", "quote"],
                                     "properties": {"fact": _s(None), "quote": _s(None)}}}
S1F["properties"]["already_replaced"] = {"type": "array", "maxItems": 6, "items": {"type": "object", "required": ["part", "quote"],
                                         "properties": {"part": _s(PARTS), "quote": _s(None)}}}

GRAPH_CRITIQUE = """STEP 3 - CHECK AGAINST THE FAILURE DATA. Below are the person's message, your ranking, and an independent check from the
machine's failure-mode table (FMEA): the symptoms it recognised in the message, which of them each of your candidates is
expected to show, and the table's own most likely parts. The table only matches symptoms; it does not understand context.
Where the table and your ranking disagree, look again at the message and decide on the evidence. Keep your first cause only
if the message supports it better. Answer consistent (true/false), problem (what is wrong, or "none"), and revised_ranking
(failure mode ids, most likely first, at most 5).
"""


def _verified(a, text):
    """Keep only quoted facts whose quote is really in the message; return the step-1 answer in the old shape."""
    obs = [o.get("fact", "") for o in a.get("observations", []) if isinstance(o, dict) and O.quote_ok(o.get("quote", ""), text)]
    rep = [r.get("part") for r in a.get("already_replaced", []) if isinstance(r, dict) and r.get("part") in PARTS
           and O.quote_ok(r.get("quote", ""), text)]
    b = dict(a); b["observations"] = obs; b["already_replaced"] = rep
    b["dropped"] = {"observations": len(a.get("observations", [])) - len(obs), "replaced": len(a.get("already_replaced", [])) - len(rep)}
    return b


def _graph_feedback(text, rank):
    try: from . import engine as E
    except ImportError: import engine as E
    ev = {s: c for s, c in E.link(text).items() if c > 0}
    names = {s: E.S[s][0] for s in ev}
    cands = []
    for m in rank[:4]:
        exp = [names[s] for s in ev if E.p_sym(m, s) >= 0.5]; un = [names[s] for s in ev if E.p_sym(m, s) < 0.2]
        cands.append({"mode": m, "part": MODE_PART.get(m), "explains": exp, "would_not_show": un})
    top = [p for p, _ in E.rank_text(text, 3)]
    return {"recognised_symptoms": list(names.values()), "your_candidates": cands, "table_top_parts": top}


def parts_from(modes, extra=()):
    out = []
    for m in list(modes) + list(extra):
        p = MODE_PART.get(m)
        if p and p not in out: out.append(p)
    return out


PROMPT = os.environ.get("R_PROMPT", "steps")      # steps = thesis method; direct = one plain call; evidence = steps + evidence labels
EVIDENCE_RULE = ("\nFor every observation and every candidate, label the support as STATED (said in the message), DERIVED (follows "
                 "from stated facts and the documentation; name the inputs and the rule) or ASSUMED (not supported). Do not rank a "
                 "candidate first on ASSUMED support; if two candidates are only separated by an assumption, say so.")
DIRECT = "Answer using the printer documentation. Which failure modes most likely cause the problem in this message? Message: "
SD = {"type": "object", "required": ["ranking"], "properties": {"ranking": {"type": "array", "minItems": 1, "maxItems": 5, "items": _s(MODES)}}}


def reason(text):
    if PROMPT == "direct":
        out = {"ok": False, "ranked_parts": [], "ranked_modes": [], "steps": {}}
        d = O.ask(system(), DIRECT + text, SD, 300, CTX); out["steps"]["direct"] = d
        r = [m for m in d.get("ranking", []) if m in MODE_PART]
        if r: out.update(ok=True, ranked_modes=r, ranked_parts=parts_from(r), revised=False)
        return out
    return _reason(text)


def _reason(text):
    """Returns {'ranked_parts', 'ranked_modes', 'steps', 'ok'}; ok=False if the model did not answer (no fallback ranking)."""
    sysm = system(); out = {"ok": False, "ranked_parts": [], "ranked_modes": [], "steps": {}}
    if FACTS:
        raw = O.ask(sysm, ANALYSE + FACTS_RULE + "\n" + text, S1F, 1800, CTX); a = _verified(raw, text)
    else:
        a = O.ask(sysm, ANALYSE + (EVIDENCE_RULE + "\n" if PROMPT == "evidence" else "") + text, S1, 1500, CTX)
    out["steps"]["analyse"] = a
    cands = [c.get("mode") for c in a.get("candidates", []) if c.get("mode") in MODE_PART]
    if not cands: return out
    b = O.ask(sysm, CHECK + (EVIDENCE_RULE + "\n" if PROMPT == "evidence" else "") + json.dumps({"message": text, "observations": a.get("observations", []), "already_replaced": a.get("already_replaced", []),
                                         "candidates": a.get("candidates", [])}, ensure_ascii=False), S2, 1200, CTX)
    out["steps"]["check"] = b
    rank = [m for m in b.get("ranking", []) if m in MODE_PART] or cands
    reasons = {c.get("mode"): c for c in b.get("checks", [])}
    ranking = [{"mode": m, "failure": next((x["name"] for x in K.M if x["id"] == m), m), "check": reasons.get(m, {})} for m in rank]
    if CRIT == "none":
        c = {"consistent": True, "problem": "none", "revised_ranking": rank}
    elif CRIT == "graph":
        c = O.ask(sysm, GRAPH_CRITIQUE + json.dumps({"message": text, "observations": a.get("observations", []), "ranking": ranking,
                                                    "failure_table_check": _graph_feedback(text, rank)}, ensure_ascii=False), S3, 600, CTX)
    else:
        c = O.ask(sysm, CRITIQUE + json.dumps({"message": text, "observations": a.get("observations", []),
                                                "ranking": ranking}, ensure_ascii=False), S3, 600, CTX)
    out["steps"]["critique"] = c
    final = [m for m in c.get("revised_ranking", []) if m in MODE_PART] or rank
    out["ranked_modes"] = final; out["ranked_parts"] = parts_from(final, rank + cands); out["ok"] = True
    out["revised"] = c.get("consistent") is False
    return out
