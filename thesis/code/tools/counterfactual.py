"""Counterfactual machine experiment (protocol: eval/counterfactual/protocol.md).

Does the language model diagnose from the supplied documentation or from what it learned about 3D printers in training?
  A  unknown machine: brand/model names removed from the knowledge pack and the messages; part and failure-mode ids replaced
     by neutral codes (unit_01, fault_001); answers mapped back and scored as usual.
  B  modified machine: the documentation describes 7 owner modifications that make the usual cause of a symptom impossible
     and name another cause; the 21 affected cases show whether the model follows the documentation or its habit.

    python tools/counterfactual.py build          writes eval/counterfactual/pack_anon.txt, pack_mod.txt, anon_map.json
    python tools/counterfactual.py run F3         one run (LLM_MODEL from the environment); all 144 cases; cached, resumable
Runs: F1 normal/direct, F2 anon/direct, F3 mod/direct, F4 mod/three steps (27B);  F5 normal/direct, F6 mod/direct (9B).
"""
import os, sys, re, json, csv, time, random, pathlib
os.environ.setdefault("STUB", "1"); os.environ["FMEA_NO_LEARN"] = "1"
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import evaluate as EV, reasoner as R, orchestrator as O

OUT = A / "eval" / os.environ.get("CF_OUT", "counterfactual"); OUT.mkdir(parents=True, exist_ok=True)
PACK = (A / "data" / "knowledge_pack.txt").read_text(encoding="utf-8")
RUNS = {"F1": ("normal", "direct"), "F2": ("anon", "direct"), "F3": ("mod", "direct"), "F4": ("mod", "steps"),
        "F5": ("normal", "direct"), "F6": ("mod", "direct"),
        "G1": ("normal", "direct"), "G3": ("mod", "direct"),      # G = Gemini via API (eval/gemini_api/protocol.md)
        "H1": ("normal", "direct"),      # H1 = G1 + the facts reported later in the forum thread, fix left out (eval/thread_facts_test/protocol.md)
        "H2": ("normal", "direct"),      # H2 = H1 + the result of one separating check (eval/check_test/protocol.md)
        "H3": ("normal", "direct")}      # H3 = H1 + a misleading check pointing to a wrong part (control for H2)
FACTS = {k: v["facts"] for k, v in json.loads((A / "eval/thread_facts/all_facts.json").read_text(encoding="utf-8")).items() if v.get("facts")}
CHECKS = json.loads((A / "eval/check_test/checks.json").read_text(encoding="utf-8"))
MISLEAD = json.loads((A / "eval/check_test/misleading_checks.json").read_text(encoding="utf-8"))
CHECK_HEAD = "\n\nResult of one further check made at the machine:\n- "
FACTS_HEAD = "\n\nFurther facts the owner reported later in the same thread (observations and checks; the final fix is not included):\n"
ANSWER_RULE = ('\n\nAnswer ONLY with JSON in this form, nothing else: {"ranking": ["<failure mode id>", ...]} '
               '- the failure mode ids from the knowledge above, most likely first, at most 5.')
AFFECTED = "R06 C02 H03 H09 C03 H61 R17 H20 C06 C07 C05 H04 C01 C15 H31 C27 R15 P01 C12 R22 H18".split()
# held-out cases whose Qwen3.5 27B miss was coded "consistent with missing information" (eval/cause_coding, 7 Dec 2026)
MISSING_INFO = "C16 C19 C20 C21 C24 R17 R20 R21 R25 H07 H11 H12 H14 H15 H18 H19 H20 H25 H29 H31 H32 H39 H41 H46 H49 H56 H59 H61 H62 H68".split()

# ------------------------------------------------------------------ A: anonymisation
BRANDS = [(r"(?i)\bVORON 0\.2r1 3D PRINTER", "3D PRINTER"), (r"(?i)\s*\(SKR Pico\)", ""), (r"(?i)\bSKR Pico controller board\b", "controller board"), (r"(?i)\bSKR Pico\b", "controller board"),
          (r"(?i)\bSKR Mini E3 V2\b", "older controller board"), (r"(?i)Umbilical / Picobilical", "Umbilical"),
          (r"(?i)\bPicobilical\b", "umbilical"), (r"(?i)\bLDO docs\b", "kit documentation"), (r"(?i)\bLDO\s+V0\.\d\b", "printer"),
          (r"(?i)\bLDO\b\s*", ""), (r"(?i)\bVoron\w*(\s*V?0\.\d(r\d)?)?", "printer"), (r"(?i)\bV0(\.\d+)?(r\d)?\b", "printer"),
          (r"(?i)Mini Afterburner/Stealthburner toolhead", "toolhead"), (r"(?i)\b(Mini )?(Afterburner|Stealthburner)\b", "toolhead"),
          (r"(?i)\bstock BMG\b", "stock gears"), (r"(?i)\bBMG\s+", ""), (r"(?i)\bMeanwell\s+", "")]
LEAK = r"(?i)\b(voron|v0\.\d|v0\b|ldo|skr|pico\w*|bmg|meanwell|afterburner|stealthburner)"


def scrub(t):
    for a, b in BRANDS: t = re.sub(a, b, t)
    return t


def anon_map():
    parts = sorted(R.PARTS); modes = list(R.MODES); rnd = random.Random(7); rnd.shuffle(parts); rnd.shuffle(modes)
    return ({p: f"unit_{i + 1:02d}" for i, p in enumerate(parts)}, {m: f"fault_{i + 1:03d}" for i, m in enumerate(modes)})


def build_anon():
    pm, mm = anon_map()
    ids = sorted(list(pm.items()) + list(mm.items()), key=lambda x: -len(x[0]))
    head, *blocks = PACK.split("\nPART ")
    out = []
    for b in blocks:
        b = "PART " + b
        lines = b.split("\n")
        pid = lines[0].split()[1]
        lines[0] = lines[0].replace(f"PART {pid} |", f"PART {pm[pid]} |")
        for i, l in enumerate(lines):
            if l.strip().startswith("connections:"):
                trip = l.split("connections: ", 1)[1].split("; ")
                trip = [" ".join(pm.get(w, w) for w in t.split(" ")) for t in trip]
                lines[i] = "  connections: " + "; ".join(trip)
        b = "\n".join(lines)
        for k, v in ids:
            if "_" in k: b = re.sub(rf"\b{re.escape(k)}\b", v, b)       # single-word ids (nozzle, toolhead) only in the slots above
        out.append((pm[pid], scrub(b).rstrip("\n")))
    txt = scrub(head).rstrip("\n") + "\n\n" + "\n\n".join(b for _, b in sorted(out)) + "\n"
    (OUT / "pack_anon.txt").write_text(txt, encoding="utf-8")
    (OUT / "anon_map.json").write_text(json.dumps({"parts": pm, "modes": mm}, indent=1), encoding="utf-8")
    return txt


# ------------------------------------------------------------------ B: modified machine
# (number, immune part, documented cause part, new failure-mode id, name, statement, extra symptoms, check)
MODS = [
    (1, "hotend_thermistor", "umbilical_wiring", "toolcable_temp_signal", "temperature signal fault in the toolhead connector of the umbilical cable",
     "The hotend thermistor is potted into the heater block with welded leads and is monitored by the board; it does not fail in service. "
     "Temperature reading faults on this machine (ADC out of range, wrong, offset or jumping hotend readings) come from the toolhead "
     "connector of the umbilical cable.", [], "Reseat and inspect the toolhead connector of the umbilical cable; measure the thermistor signal at the board end while moving the cable."),
    (2, "hotend_heater", "power_supply", "psu_sag_heating", "24 V power supply sagging or tripping under heater load",
     "The hotend heater has two redundant heating elements and a thermal fuse; a failing element does not stop heating, and a short blows the "
     "fuse instead of loading the supply. Slow hotend heating, 'not heating at expected rate' and power-supply shut-downs or restarts while "
     "heating are caused by the 24 V power supply sagging under load.",
     ["Does the power supply switch off or the printer restart when the hotend starts heating (often)"],
     "Measure the 24 V output while the hotend heats; check the supply's rating, fan and output voltage setting."),
    (3, "z_endstop", "toolhead", "nozzle_probe_fault", "nozzle-contact Z probe in the toolhead faulty or its mount loose",
     "The Z endstop switch is removed; Z homing and the first-layer height use a nozzle-contact probe built into the toolhead. "
     "First-layer height problems come from the toolhead probe and its mount.", [],
     "Check the probe repeatability (PROBE_ACCURACY) and that the toolhead and probe mount are tight."),
    (4, "bed_heater", "controller_board", "bed_relay_fault", "bed heater relay on the controller board failed",
     "The bed heater is a sealed mica heater that does not fail in service; it is switched by a relay on the controller board. Bed heating "
     "faults come from the relay on the controller board, not from the heater.", [],
     "Listen for the relay click when the bed is switched on; measure the relay output on the controller board."),
    (5, "extruder_motor", "umbilical_wiring", "toolcable_extruder_link", "extruder drive signal or supply lost in the umbilical cable",
     "The extruder motor is a closed-loop motor with its own driver on the toolhead board; it is supplied and controlled through the umbilical "
     "cable and does not fail in service. Extruder skipping, weak or reversed extrusion, clicking and extruder driver faults come from the "
     "umbilical cable and its connectors.", [], "Reseat both ends of the umbilical cable; check the extruder signal and 24 V at the toolhead board while moving the cable."),
    (6, "filament_runout_sensor", "firmware_config_macros", "door_pause_macro", "PAUSE macro linked to the enclosure door switch",
     "The filament runout sensor is not fitted on this machine. Unexpected pauses come from the PAUSE macro that is linked to the enclosure "
     "door switch in the printer configuration.", ["Does the print pause by itself (usually)"],
     "Check the door switch section and the PAUSE macro in printer.cfg; watch the door switch state in the console."),
    (7, "hotend_fan", "dc_power_wiring", "fan_supply_wiring", "hotend fan supply interrupted in the 24 V DC wiring loom",
     "The hotend (heatsink) fan is an industrial ball-bearing fan wired directly to the 24 V supply through the DC wiring loom; it is not "
     "switched by the board and does not wear out in service. When it stops or slows, the cause is the DC power wiring.", [],
     "Measure 24 V at the fan connector of the DC loom; check the crimps and the loom connector."),
]
NEW_MODES = {m[3]: m[2] for m in MODS}


def _symptoms(block):
    out = []
    for l in block.split("\n"):
        if l.strip().startswith("FAILURE ") and "Symptoms: " in l:
            for s in l.split("Symptoms: ", 1)[1].rsplit(". Check:", 1)[0].split("; "):
                key = re.sub(r"\s*\((almost always|usually|often|sometimes)\)$", "", s)
                if key not in [re.sub(r"\s*\((almost always|usually|often|sometimes)\)$", "", x) for x in out]: out.append(s)
    return out


def build_mod():
    head, *blocks = PACK.split("\nPART ")
    blocks = {b.split()[0]: "PART " + b.rstrip("\n") for b in blocks}
    head = head.replace("a microswitch Z endstop at the bottom", "Z homing with a nozzle-contact probe in the toolhead (modification 3)")
    sec = ["MACHINE-SPECIFIC MODIFICATIONS. This machine differs from the standard build. These statements override the standard "
           "part descriptions below:"] + [f"  Modification {n}: {s}" for n, _, _, _, _, s, _, _ in MODS]
    for n, imm, cause, mid, name, stmt, extra, chk in MODS:
        b = blocks[imm]; sym = [x for x in _symptoms(b) if "Measured" not in x and "noise" not in x] + extra
        lines = b.split("\n")
        lines = [re.sub(r"^  FAILURE (\w+): ", rf"  FAILURE \1 (DOES NOT OCCUR ON THIS MACHINE, see modification {n}): ", l) for l in lines]
        lines.insert(2, f"  modified on this machine (modification {n}): {stmt}")
        blocks[imm] = "\n".join(lines)
        blocks[cause] += f"\n  FAILURE {mid}: {name} (modification {n}). Symptoms: " + "; ".join(sym) + f". Check: {chk}"
    for p in blocks:     # modification 7: the hotend fan is no longer driven by the board
        blocks[p] = re.sub(r"(controller_board (drives|powers) hotend_fan|hotend_fan connects_to controller_board)(; )?", "", blocks[p]).replace("; \n", "\n")
    blocks["hotend_fan"] = blocks["hotend_fan"].replace("  connections: ", "  connections: dc_power_wiring powers hotend_fan; ", 1)
    blocks["dc_power_wiring"] = blocks["dc_power_wiring"].replace("  connections: ", "  connections: dc_power_wiring powers hotend_fan; ", 1)
    blocks["extruder_motor"] = blocks["extruder_motor"].replace("  connections: ", "  connections: umbilical_wiring feeds extruder_motor (toolhead driver board); ", 1)
    blocks["toolhead"] = blocks["toolhead"].replace("  connections: ", "  connections: toolhead carries the nozzle-contact Z probe; ", 1)
    txt = head.rstrip("\n") + "\n\n" + "\n".join(sec) + "\n\n" + "\n\n".join(blocks[p] for p in sorted(blocks)) + "\n"
    (OUT / "pack_mod.txt").write_text(txt, encoding="utf-8")
    return txt


def build():
    a = build_anon(); m = build_mod()
    leaks = sorted(set(x.lower() for x in re.findall(LEAK, a)))
    msgs = [scrub(t) for v in EV.load().values() for _, t, _, _ in v]
    mleaks = sorted(set(x.lower() for t in msgs for x in re.findall(LEAK, t)))
    ids_left = [p for p in list(R.MODES) + [p for p in R.PARTS if "_" in p] if re.search(rf"\b{p}\b", a)]
    print(f"pack_anon: {len(a)} chars; brand words left: {leaks or 'none'}; ids left: {ids_left or 'none'}; brand words left in messages: {mleaks or 'none'}")
    print(f"pack_mod: {len(m)} chars (normal {len(PACK)}); new failure modes: {', '.join(NEW_MODES)}")


# ------------------------------------------------------------------ runs
ROLE = ("\n\nYou are a senior {who} technician. You know the printer through the knowledge above and through your own engineering "
        "knowledge (mechanics, electronics, heat, firmware). Reason carefully and physically. Use only failure mode ids and part ids that appear above.")


def run(name):
    cond, prompt = RUNS[name]
    model = O.MODEL; S = EV.load()
    if cond == "anon":
        pack = build_anon(); pm, mm = anon_map(); back = {v: k for k, v in mm.items()}
        sysm = pack + ROLE.format(who="printer"); enum = sorted(back)
    else:
        pack = PACK if cond == "normal" else build_mod()
        sysm = pack + ROLE.format(who="Voron 0.2"); enum = list(R.MODES) + (list(NEW_MODES) if cond == "mod" else [])
    if cond == "mod":                         # the three-step method reads the same modified pack and knows the new failure modes
        for m, p in NEW_MODES.items():
            if m not in R.MODES: R.MODES.append(m)     # the step schemas hold this list object, so their enums grow too
            R.MODE_PART[m] = p
        R.PACK_FILE = OUT / "pack_mod.txt"; R.CTX = 24576    # the modified pack is about 2,500 tokens longer
    if os.environ.get("CF_ANSWER_RULE") == "1": sysm += ANSWER_RULE     # API providers without schema enforcement
    sel = {"affected": set(AFFECTED), "missinginfo": set(MISSING_INFO)}.get(os.environ.get("CF_ONLY", ""))
    if name == "H1": sel = set(FACTS)                      # only cases with thread facts
    if name in ("H2", "H3"): sel = set(CHECKS)             # only the cases H1 (Nemotron) still missed
    only_aff = sel is not None
    split = tuple(int(v) for v in os.environ["CF_SPLIT"].split("/")) if os.environ.get("CF_SPLIT") else None
    order = {cid: i for i, cid in enumerate(sorted(c for v in S.values() for c, _, _, _ in v if not only_aff or c in sel))}
    schema = {"type": "object", "required": ["ranking"], "properties": {"ranking": {"type": "array", "minItems": 1, "maxItems": 5,
              "items": {"type": "string", "enum": enum}}}}
    part_of = dict(R.MODE_PART); part_of.update(NEW_MODES)
    f_jsonl = OUT / f"steps_{name}.jsonl"; f_csv = OUT / f"results_{name}.csv"
    done = {json.loads(l)["id"] for l in open(f_jsonl, encoding="utf-8")} if f_jsonl.exists() else set()
    t0 = time.time()
    for s, cases in S.items():
        for cid, text, ok, prim in cases:
            if cid in done or (only_aff and cid not in sel): continue
            if split and order[cid] % split[1] != split[0] - 1: continue      # CF_SPLIT=k/n: this laptop runs share k of n
            t = time.time(); msg = scrub(text) if cond == "anon" else text
            if name in ("H1", "H2", "H3"): msg = text + FACTS_HEAD + "\n".join("- " + f for f in FACTS[cid])
            if name == "H2": msg += CHECK_HEAD + CHECKS[cid]["check"]
            if name == "H3": msg += CHECK_HEAD + MISLEAD[cid]["check"]
            if prompt == "direct":
                d = O.ask(sysm, R.DIRECT + msg, schema, 300, R.CTX)
                if not d.get("ranking") and os.environ.get("PROVIDER") == "openai": continue   # failed or rate-limited call: not stored, retried next run
                modes = [back.get(m) if cond == "anon" else m for m in d.get("ranking", [])]
                modes = [m for m in modes if m in part_of]; raw = d
            else:
                r = R.reason(msg); modes = r.get("ranked_modes", []); raw = r
            parts = []
            for m in modes:
                if part_of[m] not in parts: parts.append(part_of[m])
            if prompt != "direct" and raw.get("ranked_parts"): parts = raw["ranked_parts"]
            rec = {"id": cid, "set": s, "primary": prim, "ok": sorted(ok), "modes": modes, "parts": parts[:5], "model": model,
                   "run": name, "secs": round(time.time() - t), "raw": raw}
            with open(f_jsonl, "a", encoding="utf-8") as fh: fh.write(json.dumps(rec, ensure_ascii=False, default=str) + "\n")
            print(cid, name, parts[:3], f"{rec['secs']}s", flush=True)
    if not f_jsonl.exists(): print(f"{name}: no answers stored (check the API key and model name)"); return
    recs = [json.loads(l) for l in open(f_jsonl, encoding="utf-8")]
    with open(f_csv, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["id", "set", "primary", "ok", "top1", "top3", "model", "run"])
        for r in recs: w.writerow([r["id"], r["set"], r["primary"], " ".join(r["ok"]), (r["parts"] or [""])[0], " ".join(r["parts"][:3]), r["model"], r["run"]])
    n = len(recs); p1 = sum(bool(r["parts"]) and r["parts"][0] == r["primary"] for r in recs)
    a1 = sum(bool(r["parts"]) and r["parts"][0] in r["ok"] for r in recs)
    print(f"{name} ({cond}, {prompt}, {model}): {n} cases, exact first {p1}, accepted first {a1}, {round((time.time() - t0) / 60)} min")


if __name__ == "__main__":
    if sys.argv[1:2] == ["build"]: build()
    elif sys.argv[1:2] == ["run"]: run(sys.argv[2])
    else: print(__doc__)
