"""Build ONE unified knowledge database of the Voron 0.2 from everything the project created: data/voron_knowledge.db (SQLite).

Tables
  parts            the 31 diagnostic parts (28 of the component model + 3 power/bed parts): name, class, function, source
  links            part-to-part connections with their origin: hand-graph, hand-card, auto-config, vision-manual
  params, pins     correct values and board pins read from the firmware configuration
  failure_modes    67 failure modes: part, name, prior, check, source          (the symptom graph)
  mode_symptoms    348 links failure mode -> symptom with P(symptom | mode)   (the symptom graph)
  symptoms         106 symptoms: yes/no question, check type                  (the symptom graph)
  wordings         625 technician wordings of the symptoms                     (the symptom graph)
  fixes            repair steps per failure mode
  card_failures    class-level failure modes of the component cards (arms C/G)
  cases            the case memory: collected cases (with their split) and cases confirmed in the assistant
  manual_values    checkable values read from the manual pictures (if results/all_values.csv exists)
  meta             build date and counts

The symptom-graph engine (src/fmea/engine.py) reads failure modes, symptoms, wordings and fixes from this database.
Rebuild after changing any source:   py -3.12 tools\\build_unified_db.py [path to Voron_Manual_Pages\\results]
"""
import sys, json, csv, ast, sqlite3, runpy, pathlib, time
A = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(A / "src"))
VISION = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else A.parents[1] / "Voron_Manual_Pages" / "results"
DB = A / "data" / "voron_knowledge.db"

from fmea.kb_modes import M
from fmea.kb_symptoms import S
from fmea.kb_fixes import FIX
from assistant_v2.extra_parts import EXTRA

SCHEMA = """
CREATE TABLE parts(id TEXT PRIMARY KEY, name TEXT, subsystem TEXT, class TEXT, function TEXT, source TEXT, origin TEXT);
CREATE TABLE links(a TEXT, relation TEXT, b TEXT, origin TEXT, source TEXT, page TEXT, confidence TEXT);
CREATE TABLE params(part TEXT, key TEXT, value TEXT, source TEXT);
CREATE TABLE pins(part TEXT, role TEXT, board_pin TEXT, source TEXT);
CREATE TABLE failure_modes(id TEXT PRIMARY KEY, part TEXT, name TEXT, prior REAL, check_text TEXT, source TEXT, ord INTEGER);
CREATE TABLE mode_symptoms(mode TEXT, symptom TEXT, p REAL, ord INTEGER);
CREATE TABLE symptoms(id TEXT PRIMARY KEY, question TEXT, check_type TEXT, ord INTEGER);
CREATE TABLE wordings(symptom TEXT, text TEXT, ord INTEGER);
CREATE TABLE fixes(mode TEXT, step INTEGER, text TEXT);
CREATE TABLE card_failures(part TEXT, mode TEXT, symptom TEXT, check_text TEXT);
CREATE TABLE cases(id TEXT, text TEXT, part TEXT, ok TEXT, split TEXT, origin TEXT);
CREATE TABLE manual_values(page TEXT, part TEXT, quantity TEXT, value TEXT, unit TEXT, note TEXT);
CREATE TABLE meta(key TEXT PRIMARY KEY, value TEXT);
"""

def build():
    if DB.exists(): DB.unlink()
    con = sqlite3.connect(DB); con.executescript(SCHEMA); q = con.execute
    comp = runpy.run_path(str(A / "data/kg/components.yaml.py"))["COMPONENTS"]
    kg = json.loads((A / "data/kg/kg.json").read_text(encoding="utf-8"))
    for pid, c in comp.items():
        q("INSERT INTO parts VALUES (?,?,?,?,?,?,?)", (pid, c["name"], c["subsystem"], c["cls"], c["function"], c["src"], "component model"))
    for pid, c in EXTRA.items():
        q("INSERT INTO parts VALUES (?,?,?,?,?,?,?)", (pid, c["name"], c.get("subsystem", ""), c.get("class", ""), c.get("function", ""), "BOM / electrical documentation", "added for the symptom graph"))
    # links
    for e in json.loads((A / "data/graph/graph.json").read_text(encoding="utf-8"))["edges"]:
        q("INSERT INTO links VALUES (?,?,?,?,?,?,?)", (e["src"], e["rel"], e["dst"], "auto-config" if e.get("how", "").startswith("automatic") else "hand-graph", e.get("source", ""), "", "high"))
    src = (A / "src/build_kg.py").read_text(encoding="utf-8"); i = src.index("RELATIONS = [")
    for a, r, b in ast.literal_eval(src[i:src.index("]\n", i) + 1].split("=", 1)[1].strip()):
        q("INSERT INTO links VALUES (?,?,?,?,?,?,?)", (a, r, b, "hand-card", "assembly manual / wiring docs", "", "high"))
    nv = 0
    f = VISION / "all_connections.csv"
    if f.exists():
        for r in csv.DictReader(f.read_text(encoding="utf-8", errors="ignore").splitlines()):
            q("INSERT INTO links VALUES (?,?,?,?,?,?,?)", (r["component_a"].strip(), r["relation"].strip(), r["component_b"].strip(), "vision-manual", r["evidence"], r["page"], r["confidence"])); nv += 1
    # params and pins (from the cards, which were filled from the firmware configuration)
    for pid, c in kg.items():
        for p in c["parameters"]: q("INSERT INTO params VALUES (?,?,?,?)", (pid, p["key"], str(p["value"]), p["source"]))
        for x in c["connections"]: q("INSERT INTO pins VALUES (?,?,?,?)", (pid, x["role"], x["board_pin"], x["source"]))
        for fm in c["failure_modes"]: q("INSERT INTO card_failures VALUES (?,?,?,?)", (pid, fm["mode"], fm["symptom"], fm["check"]))
    # the symptom graph (order kept, so the engine behaves exactly as with the Python files)
    for k, m in enumerate(M):
        q("INSERT INTO failure_modes VALUES (?,?,?,?,?,?,?)", (m["id"], m["part"], m["name"], m.get("prior", 1.0), m["check"], m["src"], k))
        for j, (sid, p) in enumerate(m["s"].items()): q("INSERT INTO mode_symptoms VALUES (?,?,?,?)", (m["id"], sid, p, j))
    for k, (sid, (question, how, says)) in enumerate(S.items()):
        q("INSERT INTO symptoms VALUES (?,?,?,?)", (sid, question, how, k))
        for j, w in enumerate(says): q("INSERT INTO wordings VALUES (?,?,?)", (sid, w, j))
    for mid, steps in FIX.items():
        for j, t in enumerate(steps, 1): q("INSERT INTO fixes VALUES (?,?,?)", (mid, j, t))
    # case memory
    for c in json.loads((A / "data/case_base.json").read_text(encoding="utf-8")):
        q("INSERT INTO cases VALUES (?,?,?,?,?,?)", (c["id"], c["text"], c["part"], " ".join(c.get("ok", [c["part"]])), c.get("split", ""), "collected"))
    lf = A / "data/confirmed_cases.jsonl"
    if lf.exists():
        for l in lf.read_text(encoding="utf-8").splitlines():
            try: c = json.loads(l); q("INSERT INTO cases VALUES (?,?,?,?,?,?)", (c["id"], c["text"], c["part"], c["part"], "learned", "confirmed in the assistant"))
            except Exception: pass
    vf = VISION / "all_values.csv"
    if vf.exists():
        for r in csv.DictReader(vf.read_text(encoding="utf-8", errors="ignore").splitlines()):
            q("INSERT INTO manual_values VALUES (?,?,?,?,?,?)", (r.get("page"), r.get("component"), r.get("quantity"), r.get("value"), r.get("unit"), r.get("note")))
    counts = {t: con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in
              ("parts", "links", "params", "pins", "failure_modes", "mode_symptoms", "symptoms", "wordings", "fixes", "card_failures", "cases", "manual_values")}
    q("INSERT INTO meta VALUES ('built', ?)", (time.strftime("%Y-%m-%d %H:%M"),)); q("INSERT INTO meta VALUES ('counts', ?)", (json.dumps(counts),))
    con.commit(); con.close()
    return counts, nv

if __name__ == "__main__":
    counts, nv = build()
    print("Built", DB); [print(f"  {k:15s} {v}") for k, v in counts.items()]
    if not nv: print("  (no vision links: Voron_Manual_Pages/results/all_connections.csv not found)")
