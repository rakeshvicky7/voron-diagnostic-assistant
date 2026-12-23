"""FMEA-graph diagnosis engine (Prusa MK4/MK4S/CORE One copy of the Voron engine; logic and Appendix D parameters unchanged,
only the machine-specific blocks KLIPPER (= firmware messages), MENTION, QUALITY, OK_AFTER ids and texts replaced): text -> observed symptoms -> failure modes -> parts, and the next best question.

Graph:  part --has--> failure mode --shows--> symptom   (kb_modes.M, kb_symptoms.S; every edge has P(symptom | mode) and a source)
1. link(text):      which symptoms the technician described (phrase matching with stems and negation; optional embeddings)
2. posterior(ev):   Bayes over failure modes (noisy evidence, leak for unexplained symptoms), summed per part
3. next_question(): the yes/no symptom question with the best expected information gain per effort
4. Session:         a whole conversation (describe -> questions -> conclusion -> 'this part is fine' -> continue)
No language model is needed. Runs in milliseconds.
"""
import math, re, os
try:
    from .knowledge import M, S, SOURCE as KB_SOURCE      # the unified knowledge database (or the Python files, F_KB=py)
except ImportError:
    from knowledge import M, S, SOURCE as KB_SOURCE

LEAK = {"context": 0.12}          # P(symptom | a mode that does not list it); contexts are often true anyway
LEAK_DEFAULT = 0.03
COST = {"look": 1.0, "listen": 1.0, "screen": 1.0, "context": 0.8, "feel": 1.3, "test": 1.4, "measure": 2.2}
MODES = {m["id"]: m for m in M}
_PT = {}
for _m in M: _PT[_m["part"]] = _PT.get(_m["part"], 0) + _m.get("prior", 1.0)
AGG = os.environ.get("F_AGG", "sum")          # part score = sum of its failure modes ("sum", validated) or its best mode ("max", tested: better on dev, worse on held-out)
PRIOR = {m["id"]: (m.get("prior", 1.0) / _PT[m["part"]] if os.environ.get("F_PRIOR", "norm") == "norm" else m.get("prior", 1.0)) for m in M}
PARTS = sorted({m["part"] for m in M})

# ---------------------------------------------------------------- functional propagation (experiment, off by default)
# After Marandi, Hu & Modarres (2025): a fault in a supplying part shows up as the functional failure of the parts it
# supplies. For every supplier in the component graph (power, signal, drive, configuration edges) one extra "propagated"
# failure mode is added: P(symptom | supplier fault) = FP_G x the largest P(symptom | mode) among its dependents' own
# failure modes. Bayes then compares this upstream explanation with the dependents' own modes, so several symptoms on
# different dependents favour their common supplier. FP_W = prior share of the propagated mode within its part.
FP_ON = os.environ.get("F_FP", "0") == "1"
FP_G = float(os.environ.get("F_FP_G", 0.6))
FP_W = float(os.environ.get("F_FP_W", 0.3))
FP_RELS = set(os.environ.get("F_FP_RELS", "powers,carries_power_to,carries_signal_of,drives,reads_signal_of,feeds,commands").split(","))
FP_MIN_DEPS = int(os.environ.get("F_FP_MIN", 2))
def _fp_edges():
    import json, pathlib
    f = pathlib.Path(__file__).resolve().parents[2] / "data" / "graph" / "graph.json"
    deps = {}
    for e in json.loads(f.read_text(encoding="utf-8"))["edges"]:
        if e["rel"] in FP_RELS and e["src"] in _PT and e["dst"] in _PT and e["src"] != e["dst"]:
            deps.setdefault(e["src"], set()).add(e["dst"])
    return deps
if FP_ON:
    _FP_DEPS = _fp_edges()
    for _u, _ds in sorted(_FP_DEPS.items()):
        if len(_ds) < FP_MIN_DEPS: continue
        _s = {}
        for _m in M:
            if _m["part"] in _ds:
                for _sid, _p in _m["s"].items(): _s[_sid] = max(_s.get(_sid, 0.0), FP_G * _p)
        _id = "fp_" + _u
        MODES[_id] = {"id": _id, "part": _u, "name": "fault in this part stops the parts it supplies: " + ", ".join(sorted(_ds)),
                      "prior": 1.0, "s": _s, "check": "Check what this part supplies to " + ", ".join(sorted(_ds)) + " (voltage, signal, configuration).",
                      "src": "component graph (functional propagation)"}
        for _mid in [k for k, v in MODES.items() if v["part"] == _u and k != _id]: PRIOR[_mid] *= (1 - FP_W)
        PRIOR[_id] = FP_W
FP_GATE = float(os.environ.get("F_FP_GATE", 0.5))   # a propagated mode counts only if >= 2 dependents each explain a different observed symptom
def _fp_active(ev):
    """Propagated modes whose supplier explains two observed symptoms that no single one of its dependents explains
    together, i.e. two different functions fail at once (context symptoms such as 'at random times' do not count)."""
    if not FP_ON: return set()
    seen = [sid for sid, c in ev.items() if c > 0 and sid in S and S[sid][1] != "context"]
    act = set()
    for u, ds in _FP_DEPS.items():
        if "fp_" + u not in MODES: continue
        who = {sid: {d for d in ds if any(mm["part"] == d and mm["s"].get(sid, 0) >= FP_GATE for mm in M)} for sid in seen}
        who = {k: v for k, v in who.items() if v}
        ks = list(who)
        if any(not (who[a] & who[b]) for i, a in enumerate(ks) for b in ks[i + 1:]): act.add("fp_" + u)
    return act

# ---------------------------------------------------------------- text -> symptoms
STOP = set(("a an the of to is are was were be been it its this that and or for my me i we our you your so very really just then "
             "does do did doe on in at by from when while with as has have had can could will would there here some any").split())
NEG = re.compile(r"\b(no|not|never|without|n't|dont|doesnt|didnt|isnt|wasnt|cannot|cant)\b")
OK_AFTER = re.compile(r"\b(looks?|is|seems?|stays?|are|was)\s+(normal|fine|ok|okay|stable|steady|correct|good)\b")

PRINTS_FINE = re.compile(r"\b(prints?|print quality|parts?|results?)\b[^.,;]{0,20}\b(look|looks|are|is|come out|comes out)\s+(fine|good|ok|okay|perfect|normal|great)\b|\bprint(s|ing)? (fine|perfectly|well|normally)\b")
QUALITY = ("under_extrusion", "over_extrusion", "layer_shift", "ringing", "stringing", "z_banding", "not_round", "fl_high", "fl_squish", "fl_areas", "fl_varies", "no_extrusion")

USE_PRINTS_FINE = os.environ.get("F_PRINTS_FINE", "0") == "1"

# Version 2 of the reader (F_V2=1, off by default so the thesis results stay unchanged). Five machine-independent fixes
# found in the error analysis (eval/v2_reader_test.md): stemmer doubled consonants, typo fixer only for real typos,
# negation words do not count as evidence (all negations read as 'not'), matched words must be close together, 'not' inside the match.
V2 = os.environ.get("F_V2", "0") == "1"
V2P = set(os.environ.get("F_V2_PARTS", "stem,typo,strong,close,negin,dup,negnorm").split(",")) if V2 else set()   # which fixes are on (for the ablation)
NEGW = {"no", "not", "never", "without", "nothing", "n't", "dont", "doesnt", "didnt", "isnt", "wasnt", "cannot", "cant", "won't", "wont"}

def stem(w):
    for suf in ("ings", "ing", "edly", "ed", "es", "s", "ly"):
        if len(w) > len(suf) + 2 and w.endswith(suf):
            r = w[: -len(suf)]
            if 'stem' in V2P and suf in ("ing", "ings", "ed", "edly") and len(r) > 3 and r[-1] == r[-2] and r[-1] not in "aeiouls": r = r[:-1]   # stopped -> stop
            return r
    return w

def toks(t):
    t = t.lower().replace("-", " ").replace("_", " ")
    T = [stem(w) for w in re.findall(r"[a-z0-9]+(?:'[a-z]+)?", t) if w not in STOP]
    if 'negnorm' in V2P: T = ["not" if w in NEGW or w.endswith("n't") else w for w in T]   # 'no', 'never', "won't" all mean 'not'
    return T

KLIPPER = [  # Prusa Buddy firmware error screens (buddy-error-codes.yaml titles) -> symptoms. Name kept for the shared logic.
 (r"(bed|heatbed) preheat error|preheat error.{0,25}(heatbed|\bbed\b)|#?(13|26|31)201\b", ["bed_preheat_err"]),
 (r"(?<!bed )(?<!heatbed )preheat error|#?(13|26|31)202\b", ["hot_preheat_err"]),
 (r"(bed|heatbed) thermal runaway|thermal runaway.{0,15}(heatbed|\bbed\b)|#?(13|26|31)203\b", ["bed_runaway"]),
 (r"(?<!bed )(?<!heatbed )thermal runaway|#?(13|26|31)204\b", ["hot_runaway"]),
 (r"(bed|heatbed)\b[^.]{0,20}(max ?temp|overheat)|#?(13|26|31)205\b", ["bed_maxtemp"]), (r"(hotend|nozzle|print ?head|hot end)\b[^.]{0,20}max ?temp|#?(13|26|31)206\b", ["hot_maxtemp"]),
 (r"(bed|heatbed)\b[^.]{0,20}min ?temp|#?(13|26|31)207\b", ["bed_mintemp"]), (r"(hotend|nozzle|print ?head|hot end)\b[^.]{0,20}min ?temp|#?(13|26|31)208\b", ["hot_mintemp"]),
 (r"^(?!.*\b(bed|heatbed|hotend|hot end|nozzle|head)\b).*?\bmin ?temp", ["bed_mintemp", "hot_mintemp"]),   # no part named: both
 (r"^(?!.*\b(bed|heatbed|hotend|hot end|nozzle|head)\b).*?\bmax ?temp", ["bed_maxtemp", "hot_maxtemp"]),
 (r"temp(erature)? not matching|not matching expected value", ["temp_not_match"]),
 (r"homing error z|fail(ed)? to home .{0,10}\bz\b|z[ -]?(axis )?(calibration|alignment|test|level).{0,12}(fail|error)|fail(ed|s)? z[ -]?(axis )?(calibration|test)|#?(13|26|31)301\b", ["z_calib_fail"]),
 (r"homing error (x|y)|(x|y)[ -]?axis test fail|fail(ed)? to home .{0,10}\b(x|y)\b|#?(13|26|31)30[45]\b", ["homing_err_xy"]),
 (r"heater overcurrent|nozzle heater overcurrent|#?(13|26|31)308\b", ["heater_overcurrent"]),
 (r"power panic|#?(13|26|31)321\b", ["power_panic"]),
 (r"i2c (send|receive)|eeprom|bsod|blue screen|internal error|hard ?fault", ["red_screen"]),
 (r"esp (error|not connected)|#?(13|26|31)5(04|05|06|33)\b", ["esp_error"]),
 (r"load ?cell (measure failed|timeout|not calibrated|tare|test fail|calibration fail|error)|#?(13|26|31)52[5-8]\b", ["loadcell_err"]),
 (r"filament sensor.{0,20}(test|calibration).{0,10}fail", ["fsensor_test_fail"]),
 (r"stuck filament", ["stuck_fil_err"]), (r"bed level(l)?ing failed|probing failed", ["mbl_fail"]),
 (r"(hot ?end|heat ?sink) fan.{0,25}(not (spinning|running)|error|fail)", ["hotend_fan_err"]),
 (r"(print|part cooling) fan.{0,25}(not (spinning|running)|error|fail|rpm)", ["print_fan_err"]),
 (r"firmware ?(x|and)? ?(printer|hardware).{0,20}(mismatch|do not match)|unsupported printer model|firmware update required", ["fw_mismatch"]),
 (r"no usb drive (is )?detected|error mounting usb|usb flash error", ["usb_not_read"]),
 (r"filament runout|no filament detected", ["fsensor_false"]), (r"chamber .{0,15}(fan|temp|maxtemp|mintemp|overheat).{0,10}(error|fail)", ["chamber_err"]),
 (r"mcu .{0,20}overheat|mcu maxtemp", ["board_hot"]),
]
_PH = []   # (symptom id, phrase tokens, phrase)
for sid, (q, how, says) in S.items():
    for p in says:
        tk = [w for w in toks(p)]
        if len(tk) == 1 and len(p.split()) > 1: continue          # "after a while" must not shrink to just "after"
        if 'dup' in V2P and len(set(tk)) == 1 and len(p.split()) > 1: continue   # "worse and worse" must not shrink to just "worse"
        if tk: _PH.append((sid, tk, p))
VOCAB = sorted({w for _, tk, _ in _PH for w in tk}); _VSET = set(VOCAB)

def _fix_typos(T):
    """Map unknown words to the closest known word ('clicsk' -> 'click', 'rnage' -> 'range')."""
    import difflib
    out = []
    for w in T:
        if len(w) >= 4 and w not in _VSET:
            c = difflib.get_close_matches(w, VOCAB, n=1, cutoff=0.8)
            ok = c and not c[0].startswith(w) and not w.startswith(c[0])   # 'crack' is a word, not a typo of 'crackl(ing)'
            if 'typo' in V2P and ok: ok = _typo_like(w, c[0])                          # 'strong' is a word, not a typo of 'string'
            out.append(c[0] if ok else w)
        else: out.append(w)
    return out

def _typo_like(a, b):
    """True for a swapped pair of letters, one letter too many or one too few (real typos); not for a changed letter."""
    if len(a) == len(b):
        d = [i for i in range(len(a)) if a[i] != b[i]]
        return len(d) == 2 and d[1] == d[0] + 1 and a[d[0]] == b[d[1]] and a[d[1]] == b[d[0]]
    if abs(len(a) - len(b)) != 1: return False
    s, l = (a, b) if len(a) < len(b) else (b, a)
    return any(l[:i] + l[i + 1:] == s for i in range(len(l)))

_DF = {}
for _sid, _tk, _p in _PH:
    for _w in set(_tk): _DF[_w] = _DF.get(_w, 0) + 1
IDF = {w: math.log(1 + len(_PH) / n) for w, n in _DF.items()}

TOPIDF = os.environ.get("F_TOPIDF", "0") == "1"   # tested on the dev set: no gain, off

def _close(pos, matched, T, width):
    """Is there a window of `width` words holding every matched word at least once?"""
    need = set(matched); best = False
    for i in range(len(T)):
        if T[i] not in need: continue
        if set(w for w in T[i:i + width] if w in need) == need: return True
    return best

def _negated(text, start):
    left = text[max(0, start - 30):start]
    return bool(NEG.search(left.split(".")[-1].split(",")[-1]))

SEM_ON = os.environ.get("F_SEM", "0") == "1"     # meaning-based matching, off by default (thesis results unchanged)
SEM_T = float(os.environ.get("F_SEM_T", 0.72))

def link(text, min_cov=float(os.environ.get('F_COV', 0.62))):
    """Returns {symptom id: confidence (0..1, negative = described as NOT happening)}."""
    low = " " + text.lower().replace("\n", " ") + " "; out = {}
    for rx, sids in KLIPPER:
        for m in re.finditer(rx, low):
            for s in sids: out[s] = max(out.get(s, 0), 1.0)
    # sentence pieces, so a negation in one clause does not cancel another
    for piece in re.split(r"[.;!?]|\bbut\b", low):
        if OK_AFTER.search(piece):          # "the temperature looks normal" -> temperature symptoms are absent
            for s in ("hot_not_heat", "hot_spikes", "temp_off_room", "bed_not_heat", "hot_drop_fan"):
                if any(w in piece for w in ("temp", "heat", "reading")): out.setdefault(s, -0.8)
        if USE_PRINTS_FINE and PRINTS_FINE.search(piece):       # "prints look fine": quality symptoms absent (did not validate on held-out cases: off)
            for s in QUALITY: out.setdefault(s, -0.7)
        T = _fix_typos(toks(piece)); Ts = set(T)
        if not T: continue
        neg_at = {i for i, w in enumerate(T) if NEG.fullmatch(w) or w in ("no", "not", "never", "without", "nothing")}
        for sid, tk, phrase in _PH:
            need = set(tk); matched = need & Ts
            if len(need) == 1 and not matched: continue
            if len(need) >= 2 and (len(matched) < 2 or len(matched) / len(need) < float(os.environ.get("F_CNT", 0.6))): continue   # one or two shared words are not a match
            if V2 and len(need) >= 2:
                strong = [w for w in matched if w not in NEGW]
                if 'strong' in V2P and len(strong) < min(2, len([w for w in need if w not in NEGW])): continue   # 'extruder' + 'not' is not 'extruder not heating'
                pos = [i for i, w in enumerate(T) if w in matched]
                if 'close' in V2P and not _close(pos, matched, T, len(need) + 3): continue                                       # the words must stand close together
            if TOPIDF and len(need) >= 2 and max(need, key=lambda w: IDF.get(w, 1)) not in matched: continue   # the phrase's most specific word must be there
            hit = sum(IDF.get(w, 1) for w in matched) / sum(IDF.get(w, 1) for w in need)   # rare words count more
            if hit < (0.85 if S[sid][1] == "context" else min_cov): continue     # context claims need a closer match
            conf = 0.55 + 0.45 * hit if len(need) > 1 else 0.6
            first = min(i for i, w in enumerate(T) if w in matched)
            if any(first - 3 <= j < first and T[j] not in need for j in neg_at): conf = -conf   # "without any change" (but "no plastic comes out" is the symptom itself)
            elif 'negin' in V2P and len(need) >= 2 and conf > 0:                       # "the fan is not spinning": 'not' between the matched words
                pos = [i for i, w in enumerate(T) if w in matched]
                if any(min(pos) < j < max(pos) and T[j] not in need for j in neg_at) and max(pos) - min(pos) <= len(need) + 3: conf = -conf
            if abs(conf) > abs(out.get(sid, 0)): out[sid] = round(conf, 2)
    if SEM_ON:                                  # optional: meaning-based matching with embeddings (fmea/semantic.py)
        try:
            try: from . import semantic
            except ImportError: import semantic
            for sid, c in semantic.match(text, SEM_T).items():
                if sid not in out: out[sid] = c         # the word matcher keeps priority (and owns 'not')
        except Exception as e: print("semantic matching skipped:", e)
    return out

# parts the technician names (a hint, not proof: "after I replaced the belts" makes belts more likely)
MENTION = {   # part names people write (Prusa MK4/MK4S/Core One)
 "nozzle": r"\bnozzles?\b", "heatbreak_heatsink": r"heat ?break|heat ?sink(?! fan)", "heater_block": r"heater ?block|silicone sock|\bsock\b",
 "hotend_heater": r"heater (cartridge|wire)|\bheater\b(?! ?block)", "hotend_thermistor": r"(hotend|nozzle) thermistor|\bthermistor\b(?!.{0,10}bed)",
 "hotend_fan": r"hot ?end fan|heat ?sink fan", "print_fan": r"print fan|part (cooling )?fan|turbine", "extruder_motor": r"extruder motor|\be ?motor\b",
 "extruder_gearbox": r"gearbox|planetary|drive gear|extruder gears?", "extruder_idler": r"\bidler\b(?!.{0,8}pulley)|main ?plate|idler lever",
 "filament_sensor": r"filament sensor|\bfs\b|runout sensor", "ptfe_filament_path": r"\bptfe\b|spool|filament path|buffer",
 "loadcell": r"load ?cell", "loveboard_toolhead_cable": r"love ?board|main cable|extruder cable|toolhead cable", "xy_motors": r"(x|y|a|b) motors?|stepper motors?",
 "xy_belts": r"\bbelts?\b", "xy_pulleys_idlers": r"\bpulleys?\b|grub ?screw|idler pulley", "xy_rods_bearings": r"smooth rods?|\brods?\b|linear (bearing|rail)s?|bearings?",
 "z_motors_leadscrews": r"trapezoidal|lead ?screws?|threaded rods?|z motors?|z nuts?", "z_frame_rods": r"z (rods?|frame|axis frame)",
 "heatbed": r"heat ?bed(?! thermistor)", "bed_thermistor": r"bed thermistor", "print_sheet": r"\bsheets?\b|\bpei\b|satin|textured|build plate",
 "xbuddy_board": r"x ?buddy|mainboard|motherboard|main board", "psu": r"power supply|\bpsu\b", "wiring_connectors": r"connectors?|crimps?|\bwires?\b|cables?",
 "display_knob": r"display|\blcd\b|screen cable|\bknob\b|ribbon cable", "network_module": r"wi-?fi module|\besp\b|wi-?fi card",
 "firmware_configuration": r"firmware|\bfw\b", "slicer_profile": r"prusa ?slicer|\bslicer\b|\bprofile\b|g-?code", "enclosure_chamber": r"chamber|enclosure|\bvent\b",
}
MENTION_BONUS = float(os.environ.get("F_MENTION", 3.0))
def mentions(text):
    low = text.lower(); return [p for p, rx in MENTION.items() if re.search(rx, low)]

# ---------------------------------------------------------------- Bayes over failure modes
def leak(sid): return LEAK.get(S[sid][1], LEAK_DEFAULT)

def p_sym(m, sid): return _MC_P.get((m, sid)) if MC_ON and (m, sid) in _MC_P else MODES[m]["s"].get(sid, leak(sid))

# ---------------------------------------------------------------- mechanism chains (experiment, off by default)
# After Chain of Physics (Zhou et al. 2026): a failure mode that strongly produces one symptom of a physical effect
# (kb_effects.py) also produces the effect, so it partly explains the effect's other symptoms:
# P'(s | m) = max(P(s | m), MC_B x max P(s2 | m) over the other symptoms s2 of an effect that contains s).
MC_ON = os.environ.get("F_MC", "0") == "1"
MC_B = float(os.environ.get("F_MC_B", 0.35))
_MC_P = {}
if MC_ON:
    try: from .kb_effects import EFFECTS
    except ImportError: from kb_effects import EFFECTS
    for _mid, _m in MODES.items():
        for _e, (_desc, _syms) in EFFECTS.items():
            _best = max((_m["s"].get(x, 0.0) for x in _syms), default=0.0)
            if _best <= 0: continue
            for _sid in _syms:
                if _sid not in S: continue
                _own = _m["s"].get(_sid, leak(_sid))
                _sib = max((_m["s"].get(x, 0.0) for x in _syms if x != _sid), default=0.0)
                _v = max(_own, MC_B * _sib)
                if _v > _own: _MC_P[(_mid, _sid)] = max(_MC_P.get((_mid, _sid), 0.0), _v)

G_W = tuple(float(x) for x in os.environ.get("F_GW", "5,3,2").split(","))   # weight of the graph agent's (arm G) ranks 1-3; chosen on test_A

def boost_from_ranking(ranked):
    """Arm G (Qwen reading the description with cards + failure graph) proposes a top 3; it becomes a prior boost."""
    return {p: G_W[i] for i, p in enumerate(ranked[:3])}

# Knowledge rule A (experiment, off by default): "it has been like this since the build, or it started after a configuration
# or firmware change" makes a configuration cause more likely than a broken part. Configuration modes get the factor CFG_W
# when one of these context symptoms is reported. Rule B (shared supplier) is upstream() below (F_UP).
CFG_W = float(os.environ.get("F_CFG", 1.0))
CFG_TRIGGERS = ("since_build", "after_cfg_change")
CFG_MODES_EXTRA = {"ext_dir"}                     # a configuration cause filed under a hardware part (extruder direction)

def posterior(ev, excluded=(), named=(), boost=None):
    """ev: {symptom: +conf (seen) / -conf (not seen)}; named: parts the technician mentioned. Returns ({mode: p}, {part: p})."""
    logp = {}
    cfg_on = CFG_W != 1.0 and any(ev.get(s, 0) > 0 for s in CFG_TRIGGERS)
    fp_act = _fp_active(ev) if FP_ON else set()
    for mid, m in MODES.items():
        if m["part"] in excluded: continue
        if mid.startswith("fp_") and mid not in fp_act: continue      # propagated mode only when the evidence spans >= 2 dependents
        lp = math.log(PRIOR[mid]) + (math.log(MENTION_BONUS) if m["part"] in named else 0.0) + math.log((boost or {}).get(m["part"], 1.0))
        if cfg_on and (m["part"] == "firmware_config_macros" or mid in CFG_MODES_EXTRA): lp += math.log(CFG_W)
        for sid, c in ev.items():
            if sid not in S or c == 0: continue
            p = p_sym(mid, sid); a = abs(c)
            like = p if c > 0 else 1 - p
            lp += math.log(a * like + (1 - a) * 0.5 + 1e-9)        # soft evidence: confidence a mixes with 'no information'
        logp[mid] = lp
    mx = max(logp.values()); e = {k: math.exp(v - mx) for k, v in logp.items()}; z = sum(e.values())
    pm = {k: v / z for k, v in e.items()}; pp = {}
    for k, v in pm.items():
        part = MODES[k]["part"]
        pp[part] = max(pp.get(part, 0), v) if AGG == "max" else pp.get(part, 0) + v     # best explanation per part
    zp = sum(pp.values()) or 1.0; pp = {k: v / zp for k, v in pp.items()}
    return pm, dict(sorted(pp.items(), key=lambda x: -x[1]))

def _H(ps): return -sum(p * math.log2(p) for p in ps if p > 0)

def question_gain(sid, pm):
    """Expected information gain (bits) about the faulty PART from a yes/no answer to symptom sid."""
    py = sum(p * p_sym(m, sid) for m, p in pm.items())
    def part_dist(yes):
        d = {}
        for m, p in pm.items():
            w = p * (p_sym(m, sid) if yes else 1 - p_sym(m, sid)); d[MODES[m]["part"]] = d.get(MODES[m]["part"], 0) + w
        z = sum(d.values()) or 1; return [v / z for v in d.values()]
    base = {}
    for m, p in pm.items(): base[MODES[m]["part"]] = base.get(MODES[m]["part"], 0) + p
    return _H(base.values()) - (py * _H(part_dist(True)) + (1 - py) * _H(part_dist(False)))

FOCUS_MODES = int(os.environ.get("F_FOCUS", 6))      # only ask about symptoms of the most likely failure modes (stay on topic)
YES_CONF, NO_CONF = float(os.environ.get("F_YES", 0.9)), float(os.environ.get("F_NO", 0.7))   # people miss things more often than they imagine them

def next_question(ev, pm, asked, top_k_modes=10):
    ranked = sorted(pm.items(), key=lambda x: -x[1])
    top = dict(ranked[:top_k_modes]); z = sum(top.values()); top = {k: v / z for k, v in top.items()}
    focus = {sid for m, _ in ranked[:FOCUS_MODES] for sid, p in MODES[m]["s"].items() if p >= 0.3}
    best = []
    for sid, (q, how, _) in S.items():
        if sid in ev or sid in asked or sid not in focus: continue
        g = question_gain(sid, top)
        if g > 0.02: best.append((g / COST.get(how, 1.0), g, sid))
    best.sort(reverse=True)
    return best

# ---------------------------------------------------------------- a whole conversation
STOP_P, RATIO, MAX_Q, MIN_GAIN = float(os.environ.get("F_STOP_P", 0.75)), float(os.environ.get("F_RATIO", 3.0)), int(os.environ.get("F_MAX_Q", 8)), 0.04

class Session:
    def __init__(self, text="", boost=None):
        self.ev = {}; self.asked = []; self.excluded = []; self.notes = []; self.boost = boost or {}
        self.mem_boost = {}; self.similar = []        # from the case memory (confirmed past cases)
        if text: self.describe(text)
    def describe(self, text):
        self.notes.append(text)
        for s, c in link(text).items():
            if abs(c) > abs(self.ev.get(s, 0)): self.ev[s] = c
    def answer(self, sid, ans):          # ans: True / False / None (don't know)
        if sid not in self.asked: self.asked.append(sid)
        if ans is True: self.ev[sid] = YES_CONF
        elif ans is False: self.ev[sid] = -NO_CONF
    def exclude(self, part): self.excluded.append(part)
    def state(self):
        named = [p for p in mentions(" ".join(self.notes)) if p not in getattr(self, "ruled_out", [])]   # "I replaced X" is not a hint for X
        pm, pp = posterior(self.ev, self.excluded, named, combine(self.boost, self.mem_boost, getattr(self, "adjust", None))); return pm, upstream(pp)
    def step(self):
        """('ask', symptom id) or ('diagnose', part)."""
        pm, pp = self.state(); ranked = list(pp.items()); best, second = ranked[0][1], ranked[1][1] if len(ranked) > 1 else 0
        cand = next_question(self.ev, pm, self.asked)
        clear = best >= STOP_P or (best >= 0.55 and best >= RATIO * second)
        if (clear and len(self.asked) >= 1) or not cand or cand[0][1] < MIN_GAIN or len(self.asked) >= MAX_Q:
            return "diagnose", ranked[0][0]
        return "ask", cand[0][2]
    def explain(self, part):
        pm, pp = self.state(); modes = sorted([(p, m) for m, p in pm.items() if MODES[m]["part"] == part], reverse=True)
        m = MODES[modes[0][1]]; seen = [s for s, c in self.ev.items() if c > 0 and s in m["s"]]
        return {"part": part, "p": round(pp.get(part, 0), 3), "mode": m["name"], "mode_id": m["id"], "because": [S[s][0] for s in seen], "matched": [S[s][2][0] for s in seen if S[s][2]], "check": m["check"], "source": m["src"]}

OTHER_PRINTER = re.compile(r"\b(ender|bambu|anycubic|artillery|creality|cr-?10|sovol|elegoo|flashforge|voron|mk3s?\+?|prusa mini|prusa xl)\b", re.I)

def check_input(text):
    """None if the text can be diagnosed, else a short reply asking for more (or warning about another machine)."""
    if OTHER_PRINTER.search(text):
        return "I know the design of the Prusa MK4 / MK4S / CORE One only. If this is about one of them, please describe what it does."
    if not link(text) and not mentions(text):
        return ("I could not recognise a symptom yet. Please describe what you see, hear or read on the screen, e.g. "
                "'layers shift sideways', 'the extruder clicks', 'the screen says PREHEAT ERROR', 'the bed does not heat'.")
    return None

def combine(*boosts):
    out = {}
    for b in boosts:
        for p, f in (b or {}).items(): out[p] = out.get(p, 1.0) * f
    return out

# Shared upstream cause (experiment, off by default): when two or more parts that hang on the same supplier (power, signal
# wire, driver, configuration) are suspected, the supplier gets a share of their score. The edges come from the component
# graph (data/graph/graph.json; the board/config edges were read automatically from the firmware configuration).
UP_W = float(os.environ.get("F_UP", 0))
UP_RELS = {"drives", "reads_signal_of", "configures", "powers", "carries_power_to", "carries_signal_of", "commands", "feeds"}
_UP = None
def _upstream():
    global _UP
    if _UP is None:
        import json, pathlib
        _UP = {}
        f = pathlib.Path(__file__).resolve().parents[2] / "data" / "graph" / "graph.json"
        if os.environ.get("F_UP_DB") == "1":            # all links of the unified database (hand-made, config, manual pictures)
            try:
                from .knowledge import query
            except ImportError:
                from knowledge import query
            for a, r, b in query("SELECT a, relation, b FROM links"):
                if r in UP_RELS | {"carries_power_to", "carries_signal_of", "powers", "drives"} and a in _PT and b in _PT and a != b:
                    _UP.setdefault(a, set()).add(b)
            return _UP
        try:
            for e in json.loads(f.read_text(encoding="utf-8"))["edges"]:
                if e["rel"] in UP_RELS and e["src"] in _PT and e["dst"] in _PT: _UP.setdefault(e["src"], set()).add(e["dst"])
        except Exception: pass
    return _UP

def upstream(pp, w=None):
    w = UP_W if w is None else w
    if w <= 0: return pp
    out = dict(pp)
    for u, deps in _upstream().items():
        sc = sorted((pp.get(d, 0) for d in deps), reverse=True)
        if len(sc) >= 2: out[u] = out.get(u, 0) + w * sum(sc[1:])      # everything but the strongest dependent: needs two suspects
    z = sum(out.values()) or 1
    return dict(sorted(((p, v / z) for p, v in out.items()), key=lambda x: -x[1]))

def rank_text(text, k=5, g_top3=None, case_boost=None):
    """One-shot: description -> top-k parts (optionally combined with arm G's top 3 and the case memory)."""
    _, pp = posterior(link(text), named=mentions(text), boost=combine(boost_from_ranking(g_top3) if g_top3 else None, case_boost)); return list(upstream(pp).items())[:k]

if __name__ == "__main__":
    import sys
    t = " ".join(sys.argv[1:]) or "The print starts fine but after some minutes the extrusion stops and the extruder clicks"
    print(link(t)); print(rank_text(t))
