"""Build the knowledge pack (plain text, one block per part) from a machine's failure model.
Same layout as the Voron pack: part -> function / connections / correct values (optional, from parts_info.json)
-> failure modes with symptoms (as frequency words) and the confirming check.
Usage: python build_pack.py --fmea fmea_prusa --machine "Prusa MK4" [--parts_info parts_info.json] --out pack.txt
parts_info.json (optional): {part_id: {"name": "...", "function": "...", "connections": ["..."], "values": ["..."]}}
"""
import os, sys, json, argparse, importlib
os.environ.setdefault("F_KB", "py")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser(); ap.add_argument("--fmea", required=True); ap.add_argument("--machine", required=True)
ap.add_argument("--parts_info"); ap.add_argument("--out", required=True); A = ap.parse_args()
E = importlib.import_module(A.fmea + ".engine")
INFO = json.load(open(A.parts_info, encoding="utf-8")) if A.parts_info else {}
WORD = lambda p: "almost always" if p >= .85 else "usually" if p >= .65 else "often" if p >= .45 else "sometimes"
L = [f"{A.machine.upper()}: KNOWLEDGE PACK (one block per part; failure modes with symptoms and checks)", ""]
for part in sorted({m["part"] for m in E.M}):
    i = INFO.get(part, {})
    L.append(f"=== PART {part}" + (f" ({i['name']})" if i.get("name") else ""))
    if i.get("function"): L.append(f"Function: {i['function']}")
    if i.get("connections"): L.append("Connections: " + "; ".join(i["connections"]))
    if i.get("values"): L.append("Correct values: " + "; ".join(i["values"]))
    for m in [m for m in E.M if m["part"] == part]:
        L.append(f"- Failure mode {m['id']}: {m['name']}")
        for sid, p in sorted(m["s"].items(), key=lambda x: -x[1]):
            if sid in E.S: L.append(f"    {WORD(p)}: {E.S[sid][0]}")
        if m.get("check"): L.append(f"    Check: {m['check']}")
    L.append("")
open(A.out, "w", encoding="utf-8").write("\n".join(L))
print(f"wrote {A.out}: {len(L)} lines, about {len(' '.join(L).split()) * 4 // 3} tokens")
