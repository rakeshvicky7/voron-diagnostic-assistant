"""Vision experiment: connections read from the assembly-manual PICTURES (ChatGPT) vs the connections typed by hand.

Input : <project>  (and *_values.csv)
        columns: page,component_a,relation,component_b,evidence,confidence
Reference (what the project already had):
  - the 33 hand-made edges of the failure graph (data/graph/graph.json, how = "by hand")
  - the 30 hand-made links of the component cards (RELATIONS in src/build_kg.py)
  - the 23 automatic edges read from the firmware config (for the electrical part)
Pairs are compared without direction and without the relation name (A-B is the same link as B-A).
Only links between two of the project's parts count; 'frame', 'other:...' and settings are listed separately.

Run in the agent folder:   py -3.12 tools\\compare_manual_edges.py
Writes eval/manual_vision_edges.md and eval/manual_vision_new_links.csv (new links, for checking by hand).
"""
import csv, json, re, ast, pathlib, collections, sys
A = pathlib.Path(__file__).resolve().parents[1]
RES = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else A.parents[1] / "Voron_Manual_Pages" / "results"
PARTS = {'hotend_heater', 'hotend_thermistor', 'nozzle', 'heatbreak_ptfe', 'extruder_motor', 'extruder_gears_guidler', 'hotend_fan',
         'part_cooling_fan', 'xy_motors_drivers', 'xy_belts', 'xy_pulleys_idlers', 'x_linear_rail', 'y_linear_rails', 'toolhead',
         'z_motor_leadscrew', 'z_rails', 'z_endstop', 'bed_heater', 'bed_thermistor', 'bed_plate_carrier', 'controller_board',
         'umbilical_wiring', 'power_supply', 'host_computer', 'filament_runout_sensor', 'mains_power_input', 'dc_power_wiring', 'bed_thermal_fuse'}
NOT_PHYSICAL = {'firmware_config_macros', 'slicer_settings', 'filament_material'}
pair = lambda a, b: tuple(sorted((a, b)))

# ---- reference links
g = json.loads((A / "data/graph/graph.json").read_text(encoding="utf-8"))["edges"]
hand_graph = {pair(e["src"], e["dst"]) for e in g if e.get("how") == "by hand" and e["src"] not in NOT_PHYSICAL and e["dst"] not in NOT_PHYSICAL}
auto_graph = {pair(e["src"], e["dst"]) for e in g if e.get("how", "").startswith("automatic") and e["src"] not in NOT_PHYSICAL and e["dst"] not in NOT_PHYSICAL}
src = (A / "src/build_kg.py").read_text(encoding="utf-8")
rel_txt = src[src.index("RELATIONS = ["): src.index("]\n", src.index("RELATIONS = [")) + 1]
cards = {pair(a, b) for a, r, b in ast.literal_eval(rel_txt.split("=", 1)[1].strip()) if a not in NOT_PHYSICAL and b not in NOT_PHYSICAL}
REF = hand_graph | cards | auto_graph

# ---- what the vision model read
rows, bad = [], 0
files = sorted(RES.glob("*connections*.csv"))
for f in files:
    text = f.read_text(encoding="utf-8", errors="ignore").replace("```csv", "").replace("```", "")
    for r in csv.DictReader([l for l in text.splitlines() if l.strip()]):
        try:
            a, b = r["component_a"].strip().lower(), r["component_b"].strip().lower()
            rows.append({"page": r.get("page", "").strip(), "a": a, "rel": r.get("relation", "").strip(), "b": b,
                         "evidence": (r.get("evidence") or "").strip(), "conf": (r.get("confidence") or "").strip().lower(), "file": f.name})
        except Exception: bad += 1
vals = sum(max(0, len([l for l in f.read_text(encoding="utf-8", errors="ignore").splitlines() if re.match(r"^\s*\d", l)])) for f in RES.glob("*values*.csv"))

found = collections.defaultdict(list)
other = collections.Counter()
for r in rows:
    if r["a"] in PARTS and r["b"] in PARTS and r["a"] != r["b"]: found[pair(r["a"], r["b"])].append(r)
    else: other[r["a"] if r["a"] not in PARTS else r["b"]] += 1

# Links through one intermediate component that is not in the part list (e.g. belt -> x_carriage -> toolhead,
# heater -> other:hotend -> nozzle): the manual draws parts at a finer level than the 31 diagnostic parts.
nb = collections.defaultdict(set)
for r in rows:
    if r["a"] != r["b"]: nb[r["a"]].add(r["b"]); nb[r["b"]].add(r["a"])
via = set()
for mid, ns in nb.items():
    if mid in PARTS or mid == "frame": continue
    ps = sorted(n for n in ns if n in PARTS)
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)): via.add(pair(ps[i], ps[j]))
def recall(ref): return len(ref & set(found)), len(ref)
def recall2(ref): return len(ref & (set(found) | via)), len(ref)
L = ["# Connections read from the manual pictures (vision model) vs the hand-made links", "",
     f"Result files: {len(files)} connection tables, {len(rows)} rows ({bad} unreadable), {vals} value rows.", "",
     "| Reference set | Links in reference | Found directly | Share | Found directly or via one sub-part | Share |", "|---|---|---|---|---|---|"]
for name, ref in (("Hand-made failure-graph edges", hand_graph), ("Hand-made card links", cards), ("Automatic config edges (electrical)", auto_graph), ("All reference links", REF)):
    k, n = recall(ref); k2, _ = recall2(ref)
    L.append(f"| {name} | {n} | {k} | {100 * k / max(1, n):.0f} % | {k2} | {100 * k2 / max(1, n):.0f} % |")
new = sorted(set(found) - REF)
L += ["", f"Links between the project's parts found in the pictures but NOT in the reference: **{len(new)}** (check them by hand in eval/manual_vision_new_links.csv).",
      "", "Reference links missed (not found directly or via a sub-part):", ""] + [f"- {a} - {b}" for a, b in sorted(REF - set(found) - via)]
L += ["", "Rows involving 'frame' or other components (not in the part list):", ""] + [f"- {k}: {v}" for k, v in other.most_common(25)]
(A / "eval/manual_vision_edges.md").write_text("\n".join(L) + "\n", encoding="utf-8")
with open(A / "eval/manual_vision_new_links.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh); w.writerow(["component_a", "component_b", "relations", "pages", "evidence", "confidence", "correct? (yes/no)"])
    for p in new:
        R = found[p]; w.writerow([p[0], p[1], "; ".join(sorted({r["rel"] for r in R})), "; ".join(sorted({r["page"] for r in R})),
                                  " | ".join(r["evidence"] for r in R[:3]), "; ".join(sorted({r["conf"] for r in R})), ""])
print("\n".join(L[:12])); print("Saved eval/manual_vision_edges.md and eval/manual_vision_new_links.csv")
