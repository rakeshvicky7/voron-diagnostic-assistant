"""Write the whole printer knowledge as ONE compact text the language model reads in full: data/knowledge_pack.txt.

Built from the unified database (data/voron_knowledge.db): every part with its function and location (subsystem),
its connections (hand-made, firmware config, manual pictures), its correct values, and every failure mode with the
symptoms it causes (in words: almost always / usually / often / sometimes) and how to check it. About 13,000 tokens,
so it fits into Qwen 2.5 7B's context (32k) at once: the model sees the whole machine, not search fragments.
Optional: data/knowledge_pack_additions.txt (knowledge added after the gap review) is appended.
Run:  py -3.12 tools\\build_knowledge_pack.py
"""
import sys, sqlite3, pathlib
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import knowledge as K

def word(p): return "almost always" if p >= 0.8 else "usually" if p >= 0.6 else "often" if p >= 0.4 else "sometimes"

def build():
    con = sqlite3.connect(A / "data/voron_knowledge.db")
    L = ["VORON 0.2r1 3D PRINTER: COMPLETE DIAGNOSTIC KNOWLEDGE",
         "Small CoreXY printer: two A/B stepper motors (rear corners) drive two GT2 belts that move the toolhead on an MGN7 X rail,"
         " carried by two MGN7 Y rails. One Z motor with integrated lead screw moves the bed on two Z rails; a microswitch Z endstop"
         " at the bottom. SKR Pico controller board + Raspberry Pi running Klipper, Meanwell 24 V supply, umbilical cable to the"
         " toolhead (hotend heater, thermistor, fans, extruder motor). Mini Afterburner/Stealthburner toolhead, BMG gears, pancake"
         " extruder motor. Sensorless X/Y homing (TMC2209 DIAG).", "",
         "Each PART lists its function, connections, correct values and FAILURE MODES (id: name; symptoms with how often; check).", ""]
    for pid, name, sub, func in con.execute("SELECT id, name, subsystem, function FROM parts ORDER BY id"):
        L.append(f"PART {pid} | {name} | location/subsystem: {sub}")
        L.append(f"  function: {func}")
        links = sorted({(a, r, b) for a, r, b in con.execute(
            "SELECT a, relation, b FROM links WHERE (a=? OR b=?) AND a NOT LIKE 'other:%' AND b NOT LIKE 'other:%' AND a!=b", (pid, pid))})
        if links: L.append("  connections: " + "; ".join(f"{a} {r} {b}" for a, r, b in links))
        vals = [f"{k}={v}" for k, v in con.execute("SELECT key, value FROM params WHERE part=?", (pid,))]
        if vals: L.append("  correct values: " + "; ".join(vals))
        for mid, mname, chk in con.execute("SELECT id, name, check_text FROM failure_modes WHERE part=? ORDER BY ord", (pid,)):
            s = [f"{K.S[x][0].rstrip('?')} ({word(p)})" for x, p in con.execute("SELECT symptom, p FROM mode_symptoms WHERE mode=? ORDER BY ord", (mid,))]
            L.append(f"  FAILURE {mid}: {mname}. Symptoms: " + "; ".join(s) + f". Check: {chk}")
        L.append("")
    add = A / "data/knowledge_pack_additions.txt"
    if add.exists(): L += ["ADDITIONAL KNOWLEDGE (added after the knowledge-gap review)", add.read_text(encoding="utf-8")]
    txt = "\n".join(L); (A / "data/knowledge_pack.txt").write_text(txt, encoding="utf-8")
    return txt

if __name__ == "__main__":
    t = build(); print(f"data/knowledge_pack.txt: {len(t)} characters, about {len(t) // 4} tokens")
