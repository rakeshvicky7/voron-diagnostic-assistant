"""LLM-guided assistant on top of the unified database and the symptom graph (26 Nov 2026).

Division of work (the design principle of the thesis):
  the language model (Qwen) understands language and judges the answer;
  the symptom graph in the unified database reasons about the machine (Bayes over 67 failure modes).

One turn, for a new message:
  1. UNDERSTAND  (Qwen, 1 call)   what kind of message is it (problem / question / other printer / unrelated / greeting);
                                   which symptoms of the graph it describes BY MEANING (each with the exact words as proof);
                                   which parts the person already replaced or checked without any change ("ruled out").
  2. ROUTE        not a problem  -> a conversational answer (questions are answered from the database facts; nothing is
                                   sent to the diagnosis); a problem -> step 3.
  3. QUERY        the symptom graph: word-matched symptoms + understood symptoms, ruled-out parts weighted down (x0.1),
                                   -> ranked parts, their failure mode, check, repair, and the most useful next questions.
  4. REVIEW       (Qwen, 1 call)  is the answer satisfactory?  confident / need more information / inconsistent.
                                   It writes the reply: either the diagnosis, or "not enough to be sure, I suspect these parts,
                                   here is how to check them" plus up to 2 questions chosen from the graph's best questions.
  5. SELF-CHECK   if the review finds an inconsistency (e.g. the top suspect is a part the person already replaced, or an
                                   observation was misread) it names the correction; the correction is applied, steps 3-4 run
                                   once more, and the reply says what was revised.
A button answer (yes / no / don't know) skips step 1. Without a language model, the same flow runs with the rule-based
reader and fixed sentences, so the assistant never depends on the model to work.
"""
import os, re, json, hashlib, pathlib, urllib.request, threading
try:
    from . import engine as E, knowledge as K
    from .intent import classify_rules, REPLY
except ImportError:
    import engine as E, knowledge as K
    from intent import classify_rules, REPLY

A = pathlib.Path(__file__).resolve().parents[2]
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")
MODEL = os.environ.get("LLM_MODEL", "qwen2.5:7b-instruct")
CACHE = A / "eval" / "orchestrator_cache.json"
RULED_OUT_FACTOR = float(os.environ.get("F_RULED_OUT", 0.1))   # a part replaced or checked without change: 10x less likely (not impossible)
LLM_SEEN, LLM_NOT_SEEN = 0.75, -0.6
INTENTS = ["problem", "question", "other_printer", "unrelated", "greeting"]
PARTS = sorted({m["part"] for m in K.M})
_lock = threading.Lock()


# ---------------------------------------------------------------- talking to the model
def _cache():
    try: return json.loads(CACHE.read_text(encoding="utf-8"))
    except Exception: return {}


def ask(system, user, schema=None, max_tokens=500, ctx=8192):
    """One JSON answer from the model, cached. Returns {} if the model is not available or the answer is not valid JSON."""
    key = hashlib.md5((MODEL + os.environ.get("LLM_CACHE_TAG", "") + system + "\n" + user).encode()).hexdigest()   # LLM_CACHE_TAG: independent repeat runs
    c = _cache()
    if key in c: return c[key]
    msgs = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    try:
        if os.environ.get("PROVIDER", "").lower() == "openai":
            import sys; sys.path.insert(0, str(A / "src"))
            from provider import chat_openai
            txt = chat_openai(MODEL, msgs, None, 0.0, 42, json_mode=True, max_tokens=max_tokens)["content"]
        else:
            body = {"model": MODEL, "messages": msgs, "stream": False, "keep_alive": "60m", "format": schema or "json",
                    "options": {"temperature": 0, "seed": 42, "num_ctx": ctx, "num_predict": max_tokens}}
            if os.environ.get("LLM_THINK") in ("0", "1"):      # newer thinking models (e.g. Qwen3.5); unset = old behaviour
                body["think"] = os.environ["LLM_THINK"] == "1"
                if body["think"]: body["options"]["num_predict"] = max_tokens + int(os.environ.get("LLM_THINK_TOKENS", 4000))
            req = urllib.request.Request(OLLAMA_URL + "/api/chat", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
            txt = json.loads(urllib.request.urlopen(req, timeout=900).read())["message"]["content"]
        m = re.search(r"\{.*\}", txt or "", re.S); out = json.loads(m.group(0)) if m else {}
    except Exception as e:
        print("language model not available:", e); return {}
    with _lock:
        c = _cache(); c[key] = out; CACHE.parent.mkdir(exist_ok=True); CACHE.write_text(json.dumps(c, indent=1), encoding="utf-8")
    return out


def _words(t): return re.findall(r"[a-z0-9]+", (t or "").lower())


def quote_ok(quote, text):
    """The model must quote the message: at least 80 % of the quoted words (and at least one) must be in the message."""
    q, m = _words(quote), set(_words(text))
    return bool(q) and sum(w in m for w in q) / len(q) >= 0.8


# ---------------------------------------------------------------- 1. understand
SYM_LIST = "\n".join(f"{sid}: {q}" for sid, (q, how, says) in K.S.items())
UNDERSTAND = f"""You read messages from people about their Voron 0.2 3D printer. You do NOT diagnose and you do NOT name a faulty part.
Return JSON with:
- intent: problem (something is wrong with their printer or prints, even if vague or asked as a question like "why does my extruder click?"),
  question (asks how the printer or a part works / how to do something, no fault), other_printer (fault on a printer that is clearly not a
  Voron 0.2, another brand or model named), unrelated (not about a 3D printer, even if it says belt, motor, fan, heater), greeting.
- observations: the symptoms from the list below that the message clearly describes, in ANY wording. status "seen" if it happens,
  "not_seen" if the message says it does not happen. quote = the exact words from the message. At most 6. No guessing.
- ruled_out: parts the person says they already REPLACED, SWAPPED or CHECKED and that did NOT fix the problem. quote = exact words.
- parts_asked: parts the message asks about (for questions).
Part ids: {", ".join(PARTS)}
Symptoms (id: meaning):
{SYM_LIST}"""
U_SCHEMA = {"type": "object", "required": ["intent", "observations", "ruled_out", "parts_asked"], "properties": {
    "intent": {"type": "string", "enum": INTENTS},
    "observations": {"type": "array", "maxItems": 6, "items": {"type": "object", "required": ["symptom", "status", "quote"], "properties": {
        "symptom": {"type": "string", "enum": list(K.S)}, "status": {"type": "string", "enum": ["seen", "not_seen"]}, "quote": {"type": "string"}}}},
    "ruled_out": {"type": "array", "maxItems": 6, "items": {"type": "object", "required": ["part", "quote"], "properties": {
        "part": {"type": "string", "enum": PARTS}, "quote": {"type": "string"}}}},
    "parts_asked": {"type": "array", "maxItems": 4, "items": {"type": "string", "enum": PARTS}}}}


def understand(text, use_model=True, follow_up=False):
    """{'intent', 'observations': {sid: conf}, 'ruled_out': [part], 'parts_asked': [part], 'rejected': n, 'by': 'model'|'rules'}"""
    out = {"intent": None, "observations": {}, "ruled_out": [], "parts_asked": [], "rejected": 0, "quotes": {}, "by": "rules"}
    r = ask(UNDERSTAND, ("(Follow-up in an ongoing diagnosis.) " if follow_up else "") + "Message: " + text, U_SCHEMA, 600) if use_model else {}
    if r.get("intent") in INTENTS:
        out["by"] = "model"; out["intent"] = r["intent"]
        for o in r.get("observations", [])[:6]:
            sid = o.get("symptom")
            if sid in K.S and quote_ok(o.get("quote", ""), text):
                out["observations"][sid] = LLM_SEEN if o.get("status") == "seen" else LLM_NOT_SEEN; out["quotes"][sid] = o.get("quote")
            else: out["rejected"] += 1                 # invented or not grounded in the message: thrown away
        for o in r.get("ruled_out", [])[:6]:
            if o.get("part") in PARTS and quote_ok(o.get("quote", ""), text) and re.search(r"replac|swap|chang|new |check|tried|test|same|still|no (change|difference)|didn.?t (help|fix)|did not|without", text.lower()):
                out["ruled_out"].append(o["part"])
            else: out["rejected"] += 1
        out["parts_asked"] = [p for p in r.get("parts_asked", []) if p in PARTS]
    else:
        out["intent"] = "problem" if follow_up else classify_rules(text)
        if out["intent"] == "unrelated" and re.search(r"\b(print\w*|klipper|extrud\w*|nozzle|hotend|voron|filament|bed)\b", text.lower()):
            out["intent"] = "problem"                     # without a model: a message about the printer is treated as a problem
    for p in ruled_out_rules(text):                       # the same idea without a model (also adds what the model missed)
        if p not in out["ruled_out"]: out["ruled_out"].append(p)
    return out


NO_EFFECT = re.compile(r"no change|no difference|didn.?t (help|fix|change)|did not (help|fix|change)|still (the same|happens|there|does)|same (problem|issue|thing|result|error)|without (success|luck|any change)|nothing changed|but it still|problem persists|keeps happening")
CHANGED = re.compile(r"\b(replac\w*|swapp?\w*|changed|new|tried (a |another |a different )|exchanged|re-?installed|checked)\b")

def drop_ruled_out_mentions(ses, text):
    """'I replaced the hotend fan, no change' must not count as the symptom 'hotend fan not working': symptoms read ONLY from
    the sentence about a replaced/checked part are removed again (if the rest of the message also shows them, they stay)."""
    if not ses.ruled_out: return
    pieces = re.split(r"[.;!?]|\bbut\b", text.lower())
    about = [p for p in pieces if CHANGED.search(p) and set(E.mentions(p)) & set(ses.ruled_out)]
    if not about: return
    rest = " . ".join(p for p in pieces if p not in about)
    keep = E.link(rest) if rest.strip(" .") else {}
    for sid in E.link(" . ".join(about)):
        if sid not in keep and sid in ses.ev: ses.ev.pop(sid)


def ruled_out_rules(text):
    """Parts named in a sentence that says they were replaced/checked, when the message also says it did not help."""
    t = text.lower()
    if not NO_EFFECT.search(t): return []
    out = []
    for piece in re.split(r"[.;!?]|\bbut\b", t):
        if CHANGED.search(piece):
            for p in E.mentions(piece):
                if p not in out: out.append(p)
    return out


# ---------------------------------------------------------------- 3. query the symptom graph
def query_graph(ses):
    pm, pp = ses.state(); ranked = list(pp.items())
    best = ranked[0][1] if ranked else 0; second = ranked[1][1] if len(ranked) > 1 else 0
    top = []
    for part, p in ranked[:3]:
        ex = ses.explain(part); ex["p"] = round(p, 3); ex["fix"] = K.FIX.get(ex["mode_id"], [])
        ex["name"] = (K.query("SELECT name FROM parts WHERE id=?", (part,)) or [[part]])[0][0]
        m = E.MODES[ex["mode_id"]]
        ex["unexplained"] = [K.S[s][0] for s, c in ses.ev.items() if c > 0 and s not in m["s"]]
        top.append(ex)
    qs = [{"id": sid, "text": K.S[sid][0], "how": K.S[sid][1]} for _, _, sid in E.next_question(ses.ev, pm, ses.asked)[:4]]
    level = "high" if best >= 0.75 or (best >= 0.55 and best >= 3 * second) else "medium" if best >= 0.4 else "low"
    return {"top": top, "questions": qs, "best": round(best, 3), "second": round(second, 3), "certainty": level}


# ---------------------------------------------------------------- 4. review and reply
REVIEW = """You are a senior Voron 0.2 technician checking a diagnosis that a calculation made from the person's description.
You get: the person's words, what was understood from them, parts they already replaced or checked, and the top 3 suspects with
probability, likely failure, how to check, and observations the suspect does NOT explain.
Decide:
- verdict "confident": the first suspect clearly leads (certainty high) and explains the observations.
- verdict "need_more_information": the description is too broad or the suspects are close; do not claim a diagnosis.
- verdict "inconsistent": something is wrong with the calculation: the first suspect is a part the person already replaced or checked,
  or the first suspect leaves the main observation unexplained, or an understood observation is not what the person said.
  Then give ONE correction: rule_out_part (target = part id) or ignore_observation (target = the observation id).
Write "reply" to the person (professional, 2-5 short sentences, no more than 90 words):
- confident: name the most likely part and failure, and the check to confirm it.
- otherwise: say the description is not yet enough to be sure, name the suspects in the given order with how to check each,
  and ask for what would separate them.
Only mention parts from the suspects list. Choose up to 2 question ids from "questions" that best separate the suspects."""


def r_schema(qids, obs_ids):
    return {"type": "object", "required": ["verdict", "reason", "correction", "reply", "ask"], "properties": {
        "verdict": {"type": "string", "enum": ["confident", "need_more_information", "inconsistent"]},
        "reason": {"type": "string"},
        "correction": {"type": "object", "required": ["type", "target"], "properties": {
            "type": {"type": "string", "enum": ["none", "rule_out_part", "ignore_observation"]},
            "target": {"type": "string", "enum": ["none"] + PARTS + (obs_ids or [])}}},
        "reply": {"type": "string"},
        "ask": {"type": "array", "maxItems": 2, "items": {"type": "string", "enum": qids or ["none"]}}}}


def review(text, ses, res, ruled_out, use_model=True):
    facts = {"person_said": " / ".join(ses.notes) or text,
             "understood_observations": {sid: ("seen" if c > 0 else "not seen") + ": " + K.S[sid][0] for sid, c in ses.ev.items()},
             "already_replaced_or_checked": ruled_out, "parts_checked_fine": ses.excluded,
             "certainty": res["certainty"],
             "suspects": [{"part": t["part"], "name": t.get("name", t["part"]), "probability": t["p"], "likely_failure": t["mode"],
                           "how_to_check": t["check"], "does_not_explain": t["unexplained"]} for t in res["top"]],
             "questions": {q["id"]: q["text"] for q in res["questions"]}}
    r = ask(REVIEW, json.dumps(facts, ensure_ascii=False), r_schema([q["id"] for q in res["questions"]], list(ses.ev)), 500) if use_model else {}
    if r.get("verdict") not in ("confident", "need_more_information", "inconsistent"):
        r = {"verdict": "confident" if res["certainty"] == "high" else "need_more_information", "reason": "rule-based (no language model)",
             "correction": {"type": "none", "target": "none"}, "reply": "", "ask": [q["id"] for q in res["questions"][:2]], "by": "rules"}
    else: r["by"] = "model"
    if res["top"] and res["top"][0]["part"] in ruled_out and r["verdict"] != "inconsistent":   # self-check without the model, too
        r["verdict"] = "inconsistent"; r["reason"] = f"The first suspect ({res['top'][0]['name']}) was already replaced or checked by the person."
        r["correction"] = {"type": "rule_out_part", "target": res["top"][0]["part"]}; r["reply"] = ""
    if r["verdict"] == "confident" and res["certainty"] == "low":          # the model may not overclaim what the calculation does not support
        r["verdict"] = "need_more_information"; r["reason"] = (r.get("reason", "") + " [downgraded: the calculation is not certain]").strip()
    if not r.get("reply"): r["reply"] = template_reply(r["verdict"], res)
    return r


def template_reply(verdict, res):
    t = res["top"]
    if not t: return "I could not find a likely part yet. Please describe what you see, hear or read on the screen."
    if verdict == "confident":
        return f"The most likely cause is the {t[0]['name']} ({t[0]['mode']}). To confirm: {t[0]['check']}"
    parts = "; ".join(f"{i + 1}. {x['name']}: {x['check']}" for i, x in enumerate(t))
    return "Your description is not yet enough to be sure. I suspect, in this order: " + parts + " Please answer a question below or add more detail."


# ---------------------------------------------------------------- one turn
def new_session():
    s = E.Session(); s.adjust = {}; s.ruled_out = []; s.history = []
    return s


def apply_rule_out(ses, parts, again=False):
    for p in parts:
        if p in PARTS and (again or p not in ses.ruled_out):
            if p not in ses.ruled_out: ses.ruled_out.append(p)
            ses.adjust[p] = ses.adjust.get(p, 1.0) * RULED_OUT_FACTOR


def conversational(u, text, use_model):
    if u["intent"] in ("greeting", "unrelated", "other_printer"): return REPLY[u["intent"]]
    asked = list(dict.fromkeys(u["parts_asked"] + list(E.mentions(text))))[:3]
    facts = [K.part_facts(p) for p in asked]; facts = [f for f in facts if f]
    if use_model:
        r = ask("You answer questions about the Voron 0.2 3D printer, using ONLY the facts given (from the printer's documentation database). "
                "If the facts do not answer the question, say so briefly. 2-4 sentences. Return JSON {\"answer\": \"...\"}.",
                json.dumps({"question": text, "facts": facts}, ensure_ascii=False), None, 300)
        if r.get("answer"): return r["answer"] + " If something is wrong with your printer, describe what it does and I will help you find the cause."
    if facts:
        f = facts[0]; return f"{f['name']}: {f['function']} " + ("Known failures: " + "; ".join(f["known_failures"][:3]) + "." if f["known_failures"] else "")
    return REPLY["question"]


def turn(ses, message=None, answer=None, use_model=True, skip_intent=False):
    """Returns the reply for the page. ses: a session from new_session()."""
    notes = {"understood": [], "ruled_out": [], "rejected": 0, "self_check": "", "revised": False, "by": "rules"}
    follow_up = bool(ses.notes)
    if message:
        u = understand(message, use_model, follow_up)
        notes["by"] = u["by"]; notes["rejected"] = u["rejected"]
        if u["intent"] != "problem" and not skip_intent and not (follow_up and u["intent"] == "unrelated"):
            return {"type": "reply", "intent": u["intent"], "reply": conversational(u, message, use_model), "notes": notes, "can_diagnose": u["intent"] != "greeting"}
        ses.describe(message)                                       # word-matched symptoms (exact phrases, Klipper errors)
        for sid, c in u["observations"].items():                    # symptoms understood by meaning (the word matcher keeps priority)
            if sid not in ses.ev: ses.ev[sid] = c
        apply_rule_out(ses, u["ruled_out"])
        drop_ruled_out_mentions(ses, message)
        notes["understood"] = [("" if c > 0 else "NOT: ") + K.S[s][0] for s, c in ses.ev.items()]
        no_evidence = not ses.ev and not E.mentions(" ".join(ses.notes))
    else: no_evidence = False
    if answer:
        ses.answer(answer["id"], {"yes": True, "no": False}.get(answer["value"]))
    notes["ruled_out"] = list(ses.ruled_out)
    res = query_graph(ses); rv = review(message or "", ses, res, ses.ruled_out, use_model)
    c = rv.get("correction") or {}
    if rv["verdict"] == "inconsistent" and c.get("type") in ("rule_out_part", "ignore_observation") and c.get("target") not in (None, "", "none"):
        before = res["top"][0]["part"] if res["top"] else None
        if c["type"] == "rule_out_part" and c["target"] in PARTS: apply_rule_out(ses, [c["target"]], again=True)
        elif c["type"] == "ignore_observation" and c["target"] in ses.ev: ses.ev.pop(c["target"])
        res = query_graph(ses); rv2 = review(message or "", ses, res, ses.ruled_out, use_model)
        notes["self_check"] = f"Revised: {rv.get('reason', '')} ({c['type'].replace('_', ' ')}: {c['target']}). First suspect before: {before}, after: {res['top'][0]['part'] if res['top'] else None}."
        notes["revised"] = True; rv = rv2
        if rv["verdict"] == "inconsistent": rv["verdict"] = "need_more_information"
    else:
        notes["self_check"] = rv.get("reason", "")
    qs = [q for q in res["questions"] if q["id"] in (rv.get("ask") or [])] or res["questions"][:2]
    if rv["verdict"] == "confident": qs = []
    options = []
    if no_evidence:              # nothing concrete recognised: say so, keep the (weak) suspects, offer the concrete symptoms of the topic
        try: from .triage import clarify
        except ImportError: from triage import clarify
        cl = clarify(" ".join(ses.notes)); options = cl["options"]; rv["verdict"] = "need_more_information"
        rv["reply"] = "I understood that something is wrong, but not yet what exactly, so these suspects are only a first guess. " + cl["text"]
    ses.history.append({"message": message, "answer": answer, "verdict": rv["verdict"], "top": [t["part"] for t in res["top"]]})
    return {"type": "diagnosis" if rv["verdict"] == "confident" else "need_more", "intent": "problem", "reply": rv["reply"],
            "ranked": res["top"], "questions": qs, "options": options, "certainty": res["certainty"], "notes": notes, "verdict": rv["verdict"], "review_by": rv.get("by")}
