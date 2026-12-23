"""LLM step of the assistant: the thesis three-step reasoner (analyse -> check -> self-critique), machine-independent.
Outputs per case:  candidates = parts of the step-1 (analyse) candidate failure modes  -> shortlists.json  (used by the loop)
                   final top 3 = parts of the step-3 ranking                         -> llm_top3 in cases.json (the baseline)
Usage (Ollama, default):   set LLM_MODEL=qwen3.5:27b   (and OLLAMA_URL if not localhost)
   python shortlist_llm.py --fmea fmea_prusa --machine "Prusa MK4" --pack pack.txt --cases cases.json --out llm_out
OpenAI-compatible API:     set PROVIDER=openai, OPENAI_BASE_URL=..., OPENAI_API_KEY in your own shell. NEVER write a key into a file.
Answers are cached (llm_out/cache.json), so an interrupted run continues where it stopped. temperature 0, seed 42.
"""
import os, sys, json, re, hashlib, argparse, importlib, urllib.request
os.environ.setdefault("F_KB", "py")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument("--fmea", required=True); ap.add_argument("--machine", required=True); ap.add_argument("--pack", required=True)
ap.add_argument("--cases", required=True); ap.add_argument("--out", required=True); ap.add_argument("--ctx", type=int, default=20480)
ap.add_argument("--only", default="", help="comma-separated case ids (for a quick test)")
A = ap.parse_args()
K = importlib.import_module(A.fmea + ".engine")
MODES = [m["id"] for m in K.M]; MODE_PART = {m["id"]: m["part"] for m in K.M}; PARTS = sorted(set(MODE_PART.values()))
MODEL = os.environ.get("LLM_MODEL", "qwen3.5:27b"); OLLAMA = os.environ.get("OLLAMA_URL", "http://localhost:11434")
os.makedirs(A.out, exist_ok=True); CACHE = os.path.join(A.out, "cache.json")
cache = json.load(open(CACHE, encoding="utf-8")) if os.path.exists(CACHE) else {}

SYSTEM = (open(A.pack, encoding="utf-8").read() + f"\n\nYou are a senior {A.machine} technician. You know the machine through the "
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
CHECK = f"""STEP 2 - CHECK and RANK. Below are the observations and your candidate causes from step 1.
For each candidate decide: plausible (is it physically/mechanically/electrically possible on a {A.machine} for these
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

def ask(user, schema, max_tokens):
    key = hashlib.md5((MODEL + SYSTEM + "\n" + user).encode()).hexdigest()
    if key in cache: return cache[key]
    msgs = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}]
    txt, info = "", ""
    try:
        if os.environ.get("PROVIDER", "").lower() == "openai":
            body = {"model": MODEL, "messages": msgs, "temperature": 0, "seed": 42, "max_tokens": max_tokens,
                    "response_format": {"type": "json_object"}}
            if os.environ.get("EXTRA_BODY"): body.update(json.loads(os.environ["EXTRA_BODY"]))
            req = urllib.request.Request(os.environ["OPENAI_BASE_URL"].rstrip("/") + "/chat/completions", data=json.dumps(body).encode(),
                                         headers={"Content-Type": "application/json", "Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]})
            txt = json.loads(urllib.request.urlopen(req, timeout=900).read())["choices"][0]["message"]["content"]
        else:
            body = {"model": MODEL, "messages": msgs, "stream": False, "keep_alive": "60m", "format": schema,
                    "options": {"temperature": 0, "seed": 42, "num_ctx": A.ctx, "num_predict": max_tokens}}
            if os.environ.get("LLM_THINK") in ("0", "1"): body["think"] = os.environ["LLM_THINK"] == "1"
            req = urllib.request.Request(OLLAMA + "/api/chat", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
            r = json.loads(urllib.request.urlopen(req, timeout=900).read())
            txt = r["message"].get("content", ""); info = f"done_reason={r.get('done_reason')}, thinking chars={len(r['message'].get('thinking') or '')}"
        m = re.search(r"\{.*\}", txt or "", re.S); out = json.loads(m.group(0)) if m else {}
    except Exception as e:
        print("  model error:", str(e)[:200]); return {}
    if not out or any(k not in out for k in schema.get("required", [])):
        # never cache an empty or incomplete answer: it would silently poison every later run
        print(f"  EMPTY/INCOMPLETE answer (answer chars={len(txt or '')}, {info}). "
              "If thinking chars > 0, the model used its whole budget thinking: set LLM_THINK=0.")
        return {}
    cache[key] = out; json.dump(cache, open(CACHE, "w", encoding="utf-8"))
    return out

def parts(modes):
    o = []
    for m in modes:
        p = MODE_PART.get(m)
        if p and p not in o: o.append(p)
    return o

C = json.load(open(A.cases, encoding="utf-8"))
ids = [x for x in A.only.split(",") if x] or list(C)
SL, TOP, STEPS, FAIL = {}, {}, {}, []
for i, cid in enumerate(ids, 1):
    text = C[cid]["text"]
    a = ask(ANALYSE + text, S1, 1500)
    if not a: FAIL.append(cid)
    cands = [c.get("mode") for c in a.get("candidates", []) if c.get("mode") in MODE_PART]
    SL[cid] = parts(cands); final = []
    if cands:
        b = ask(CHECK + json.dumps({"message": text, "observations": a.get("observations", []), "already_replaced": a.get("already_replaced", []),
                                    "candidates": a.get("candidates", [])}, ensure_ascii=False), S2, 1200)
        rank = [m for m in b.get("ranking", []) if m in MODE_PART] or cands
        c3 = ask(CRITIQUE + json.dumps({"message": text, "observations": a.get("observations", []), "ranking": rank}, ensure_ascii=False), S3, 600)
        fin = [m for m in c3.get("revised_ranking", []) if m in MODE_PART] or rank
        final = parts(fin + rank + cands)[:3]; STEPS[cid] = {"analyse": a, "check": b, "critique": c3}
    TOP[cid] = final
    print(f"[{i}/{len(ids)}] {cid}: candidates {SL[cid]} | final top 3 {final}")
json.dump(SL, open(os.path.join(A.out, "shortlists.json"), "w"), indent=1)
json.dump(TOP, open(os.path.join(A.out, "llm_top3.json"), "w"), indent=1)
json.dump(STEPS, open(os.path.join(A.out, "steps.json"), "w"), indent=1)
bad = FAIL
if bad:
    print(f"STOP: {len(bad)}/{len(ids)} cases got no usable LLM answer ({', '.join(bad[:10])}{'...' if len(bad) > 10 else ''}). "
          "Do not run checkloop on these files. Fix the model settings and run this script again (good answers are cached).")
    sys.exit(2)
print("done. Copy llm_top3 into cases.json ('llm_top3') with merge_llm.py, then run checkloop.py.")
