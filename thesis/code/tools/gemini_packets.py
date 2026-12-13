"""Build the Gemini Pro (AI Studio, manual) packets: system instructions, per-person case sheets. Protocol: eval/gemini_pro/protocol.md"""
import os, sys, json, random, pathlib
os.environ.setdefault("STUB", "1")
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src")); sys.path.insert(0, str(A / "tools"))
from fmea import evaluate as EV, reasoner as R
import counterfactual as CF
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
OUT = A / "eval" / "gemini_pro"; OUT.mkdir(parents=True, exist_ok=True)
ANSWER_RULE = ('\n\nAnswer ONLY with JSON in this form, nothing else: {"ranking": ["<failure mode id>", ...]} '
               '- the failure mode ids from the knowledge above, most likely first, at most 5. Do not search the web.')
normal = CF.PACK + CF.ROLE.format(who="Voron 0.2") + ANSWER_RULE
mod = CF.build_mod() + CF.ROLE.format(who="Voron 0.2") + ANSWER_RULE
(OUT / "SYSTEM_INSTRUCTION_A_normal.txt").write_text(normal, encoding="utf-8")
(OUT / "SYSTEM_INSTRUCTION_B_modified.txt").write_text(mod, encoding="utf-8")
S = EV.load(); cases = [(cid, s, t) for s, v in S.items() for cid, t, ok, p in v]
AFF = "R06 C02 H03 H09 C03 H61 R17 H20 C06 C07 C05 H04 C01 C15 H31 C27 R15 P01 C12 R22 H18".split()
rnd = random.Random(2026); a = cases[:]; rnd.shuffle(a); b = [c for c in cases if c[0] in AFF]; rnd.shuffle(b)
people = ["person1", "person2", "person3"]
key = []
for i, who in enumerate(people):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Cases"
    hdr = ["No", "Block", "System instruction to use", "Message to paste (copy the whole cell)", "Gemini answer (paste the JSON)", "Search/grounding used? (yes/no)", "Notes"]
    ws.append(hdr)
    rows = [("A", "A_normal", c) for c in a[i::3]] + [("B", "B_modified", c) for c in b[i::3]]
    for n, (blk, sysf, (cid, s, t)) in enumerate(rows, 1):
        code = f"{who[-1]}-{n:03d}"; key.append({"code": code, "id": cid, "set": s, "block": blk, "person": who})
        ws.append([code, blk, f"SYSTEM_INSTRUCTION_{sysf}.txt", R.DIRECT + t, "", "", ""])
    for c in ws[1]: c.font = Font(name="Arial", bold=True); c.fill = PatternFill("solid", fgColor="FFFF00")
    for row in ws.iter_rows(min_row=2):
        for c in row: c.font = Font(name="Arial"); c.alignment = Alignment(wrap_text=True, vertical="top")
    for col, w in zip("ABCDEFG", (8, 7, 34, 70, 45, 14, 25)): ws.column_dimensions[col].width = w
    lg = wb.create_sheet("How to"); 
    for line in ["Fill in column E (Gemini's JSON answer) and F (yes/no) for every row. Do not change columns A-D.",
                 "Block A rows: use SYSTEM_INSTRUCTION_A_normal.txt. Block B rows: use SYSTEM_INSTRUCTION_B_modified.txt.",
                 "Full settings: see HOW_TO_RUN_GEMINI.md.",
                 'Example of a valid answer in column E: {"ranking": ["heat_creep", "nozzle_clog", "nozzle_loose"]}']:
        lg.append([line]); lg.cell(lg.max_row, 1).font = Font(name="Arial")
    lg.column_dimensions["A"].width = 120
    wb.save(OUT / f"Gemini_cases_{who}.xlsx")
(OUT / "answer_key_DO_NOT_SHARE.json").write_text(json.dumps(key, indent=1), encoding="utf-8")
print(len(key), {p: sum(k["person"] == p for k in key) for p in people}, len(normal), len(mod))
