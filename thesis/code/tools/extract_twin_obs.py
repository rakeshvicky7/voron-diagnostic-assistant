"""Turn fault reports into the virtual printer's observation vocabulary (for twin-based diagnosis).

The language model reads a report and fills, for every observation slot, one allowed answer or 'unknown', plus any numbers
the report states (temperatures, resistances, voltages, extruded length, belt Hz) and settings. It must not guess a cause.
Cases: development first messages (43), held-out first messages (101), held-out full reports with thread facts (86).
Run on Kaggle:  LLM_MODEL=qwen2.5:32b-instruct python tools/extract_twin_obs.py  -> evaluation/twin_obs_<model>.json
"""
import os, sys, json, time, pathlib
os.environ.setdefault("STUB", "1"); os.environ["FMEA_NO_LEARN"] = "1"
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import evaluate as EV, orchestrator as O
from twin.diagnose import vocabulary, MEAS_UNITS
from twin.virtual_printer import SETTINGS

V = vocabulary()
SYSTEM = ("You convert a 3D-printer (Voron 0.2, Klipper) fault report into structured observations. For EVERY slot choose the one "
          "allowed answer that the report clearly states or directly implies, otherwise 'unknown'. Do not guess the cause and do not "
          "fill a slot from general knowledge. Numbers only if the report gives them.\n\nSlots and allowed answers:\n" +
          "\n".join(f"- {k}: " + " | ".join(v) for k, v in V.items()) +
          "\n\nNumbers that may be reported (key: meaning): \n" + "\n".join(f"- {k}: {u}" for k, u in MEAS_UNITS.items()) +
          "\n\nSettings that may be reported (key: meaning): \n" + "\n".join(f"- {k}: {s[4]} ({s[3]})" for k, s in SETTINGS.items()))
SCHEMA = {"type": "object", "required": ["obs", "numbers", "settings"], "properties": {
    "obs": {"type": "object", "required": list(V), "properties": {k: {"type": "string", "enum": v + ["unknown"]} for k, v in V.items()}},
    "numbers": {"type": "array", "maxItems": 8, "items": {"type": "object", "required": ["key", "value"], "properties": {
        "key": {"type": "string", "enum": list(MEAS_UNITS)}, "value": {"type": "number"}}}},
    "settings": {"type": "array", "maxItems": 6, "items": {"type": "object", "required": ["key", "value"], "properties": {
        "key": {"type": "string", "enum": list(SETTINGS)}, "value": {"type": "number"}}}}}}

def extract(text):
    a = O.ask(SYSTEM, "Report:\n" + text, SCHEMA, 1200, 8192)
    obs = {k: v for k, v in (a.get("obs") or {}).items() if k in V and v in V[k]}
    nums = {x["key"]: x["value"] for x in a.get("numbers", []) if x.get("key") in MEAS_UNITS and isinstance(x.get("value"), (int, float))}
    sets = {x["key"]: x["value"] for x in a.get("settings", []) if x.get("key") in SETTINGS and isinstance(x.get("value"), (int, float))}
    return {"obs": obs, "meas": nums, "settings": sets, "ok": bool(a)}

if __name__ == "__main__":
    S = EV.load(); FULL = json.loads((A / "evaluation/full_reports.json").read_text(encoding="utf-8"))
    jobs = [(s, cid, "opener", t) for s in ("practice", "test_A", "test_B", "test_C", "test_D", "test_E", "test_F", "test_G", "test_H") for cid, t, ok, p in S[s]]
    jobs += [(FULL[c]["set"], c, "full", FULL[c]["report"]) for c in FULL]
    out = {}; t0 = time.time()
    for i, (s, cid, kind, text) in enumerate(jobs):
        out[f"{cid}|{kind}"] = {"set": s, **extract(text)}
        if i % 10 == 0: print(i, len(jobs), cid, kind, len(out[f"{cid}|{kind}"]["obs"]), "slots", round(time.time() - t0), "s", flush=True)
    tag = O.MODEL.replace(":", "_").replace("/", "_")
    (A / f"evaluation/twin_obs_{tag}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print("saved", len(out), "in", round((time.time() - t0) / 60), "min")
