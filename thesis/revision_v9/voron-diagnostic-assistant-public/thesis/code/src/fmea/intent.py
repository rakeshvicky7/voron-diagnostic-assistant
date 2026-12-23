"""Intent check: what kind of message is this? (step 2 of the improvement plan, 26 Nov 2026)

The word matcher cannot tell a printer fault from "my car's belt is loose": it only sees the word "belt". This module asks
the language model ONE short question before the diagnosis: which of five kinds is the message?

    problem        a report of something wrong with the printer (even vague: "my printer is broken")
    question       a question about how the printer or a part works / how to do something, without a fault
    other_printer  a fault on a printer that is clearly not a Voron 0.2 (another brand or model is named)
    unrelated      not about a 3D printer at all
    greeting       hello / thanks / small talk only

The model's answer is forced to one of these five words (JSON schema), and it does not diagnose anything.
If the model is not available or answers badly, the message is treated as 'problem' (the assistant then behaves as before),
so this check can never block a diagnosis by failing. Answers are cached in eval/intent_cache.json.

    classify(text)           -> (intent, source)   source = "model", "cache", "rules" or "fallback"
    classify_rules(text)     -> intent             the old rule-based behaviour, for comparison (no model)
"""
import os, re, json, hashlib, pathlib, threading, urllib.request

A = pathlib.Path(__file__).resolve().parents[2]
CACHE = A / "eval" / "intent_cache.json"
INTENTS = ["problem", "question", "other_printer", "unrelated", "greeting"]
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")
MODEL = os.environ.get("LLM_MODEL", "qwen2.5:7b-instruct")
_lock = threading.Lock()

PROMPT = """You sort messages sent to a repair assistant for ONE machine: the Voron 0.2 3D printer.
Read the message and answer with exactly one intent:

- problem: the person reports something wrong with their printer or a print, even if it is vague
  ("my printer is broken", "the belt stopped moving", "Klipper says ADC out of range", "why does my extruder click?").
- question: the person asks how the printer or a part works, or how to do something, and reports NO fault
  ("how does the extruder work?", "what belt tension should I use?").
- other_printer: a fault on a printer that is clearly NOT a Voron 0.2, because another brand or model is named
  (for example Ender, Prusa, Bambu, Anycubic, Creality, Voron 2.4, Trident).
- unrelated: not about a 3D printer at all (cars, washing machines, weather, homework ...), even if it uses words
  like belt, motor, fan or heater.
- greeting: only hello, thanks or small talk.

Do not diagnose. Answer only with JSON: {"intent": "<one of: problem, question, other_printer, unrelated, greeting>"}"""

SCHEMA = {"type": "object", "properties": {"intent": {"type": "string", "enum": INTENTS}}, "required": ["intent"]}


def _key(text):
    return hashlib.md5((MODEL + "|" + PROMPT + "|" + text.strip().lower()).encode()).hexdigest()


def _cache():
    try: return json.loads(CACHE.read_text(encoding="utf-8"))
    except Exception: return {}


def _ask_model(text):
    msgs = [{"role": "system", "content": PROMPT}, {"role": "user", "content": "Message: " + text}]
    if os.environ.get("PROVIDER", "").lower() == "openai":             # free cloud model (Groq etc.), same prompt
        import sys; sys.path.insert(0, str(A / "src"))
        from provider import chat_openai
        out = chat_openai(MODEL, msgs, None, 0.0, 42, json_mode=True, max_tokens=40)["content"]
    else:
        body = {"model": MODEL, "messages": msgs, "stream": False, "format": SCHEMA, "keep_alive": "60m",
                "options": {"temperature": 0, "seed": 42, "num_ctx": 2048, "num_predict": 30}}
        req = urllib.request.Request(OLLAMA_URL + "/api/chat", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        out = json.loads(urllib.request.urlopen(req, timeout=300).read())["message"]["content"]
    m = re.search(r"\{.*\}", out or "", re.S)
    intent = json.loads(m.group(0)).get("intent") if m else None
    return intent if intent in INTENTS else None


def classify(text, use_model=True):
    """(intent, source). Never raises; falls back to 'problem' so the diagnosis is never blocked by a failure."""
    if not text or not text.strip(): return "greeting", "rules"
    if not use_model: return classify_rules(text), "rules"
    k = _key(text); c = _cache()
    if k in c: return c[k], "cache"
    try:
        intent = _ask_model(text)
    except Exception as e:
        print("intent check skipped:", e); return "problem", "fallback"
    if intent is None: return "problem", "fallback"
    with _lock:
        c = _cache(); c[k] = intent; CACHE.parent.mkdir(exist_ok=True)
        CACHE.write_text(json.dumps(c, indent=1), encoding="utf-8")
    return intent, "model"


def classify_rules(text):
    """What the assistant did before (no model): other-printer names, otherwise anything with a symptom or part word is a 'problem'."""
    from fmea.engine import OTHER_PRINTER, link, mentions
    if OTHER_PRINTER.search(text): return "other_printer"
    if link(text) or mentions(text): return "problem"
    if re.fullmatch(r"\s*(hi|hello|hey|thanks|thank you|good (morning|evening))[\s!.]*", text, re.I): return "greeting"
    return "unrelated"          # the old check had no 'question'; it showed topic buttons for anything it did not recognise


REPLY = {
    "question": "That sounds like a question about how the printer works. I am made to find faults; for how parts work and fit "
                "together, the Assembly page can help. If something is wrong with your printer, describe what it does.",
    "other_printer": "I know the design of the Voron 0.2 only. If this is about a Voron 0.2, please describe what it does.",
    "unrelated": "I can only help with faults on the Voron 0.2 3D printer. If your printer has a problem, describe what it does.",
    "greeting": "Hello! Describe what your Voron 0.2 does wrong: what you see or hear, when it happens, and any message on the screen.",
}
