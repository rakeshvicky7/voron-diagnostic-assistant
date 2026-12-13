"""Blind second coding of first-place misses by RR (eval/cause_coding).
    python tools/blind_sheet.py make     writes blind_coding_RR.xlsx (no AI codes) and blind_sample_key.csv (AI codes, do not open)
    python tools/blind_sheet.py score    reads RR's filled sheet, reports agreement (Cohen's kappa) with the AI rater
Sample fixed before coding: 30 of the 74 coded cases, stratified by the AI code (M 20, E 6, L 3, K 1), seed 2026."""
import os, sys, csv, random, pathlib
os.environ.setdefault("STUB", "1")
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
D = A / "eval" / "cause_coding"; XL = D / (sys.argv[2] if len(sys.argv) > 2 else "blind_coding_RR.xlsx"); KEY = D / "blind_sample_key.csv"
RUN_ORDER = ["R_held_27B_pack", "dev_27B_pack_rep1", "dev_9B_pack", "dev_35B_A3B_pack", "dev_27B_nopack"]
NAMES = {"R_held_27B_pack": "27B", "dev_27B_pack_rep1": "27B", "dev_9B_pack": "9B", "dev_35B_A3B_pack": "35B-A3B", "dev_27B_nopack": "27B no pack"}


def make():
    from fmea import evaluate as EV
    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    S = EV.load(); T = {c: (t, ok, p) for s, v in S.items() for c, t, ok, p in v}
    ai = {r["id"]: r for r in csv.DictReader(open(D / "case_evidence_coding.csv", encoding="utf-8"))}
    firsts = {}
    for r in csv.DictReader(open(D / "coded_misses_final.csv", encoding="utf-8")):
        firsts.setdefault(r["id"], []).append((RUN_ORDER.index(r["run"]), NAMES[r["run"]], r["first"]))
    rnd = random.Random(2026); sample = []
    for code, n in (("M", 20), ("E", 6), ("L", 3), ("K", 1)):
        ids = sorted(i for i, r in ai.items() if r["evidence_status"] == code); sample += rnd.sample(ids, n)
    rnd.shuffle(sample)
    with open(KEY, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["no", "id", "ai_code", "ai_reason"])
        for k, i in enumerate(sample, 1): w.writerow([k, i, ai[i]["evidence_status"], ai[i]["reason"]])
    F = Font(name="Arial", size=10); B = Font(name="Arial", size=10, bold=True); W = Alignment(wrap_text=True, vertical="top")
    wb = Workbook(); ins = wb.active; ins.title = "Instructions"
    lines = ["Blind coding of model misses - second rater (RR)", "",
             "Each row is a case where the model did NOT rank the labelled faulty part first. Decide WHY, using only the",
             "first report (column C), the labelled part (D), the accepted alternatives (E) and the model's first choice (F).",
             "Do not look up the AI codes (blind_sample_key.csv) before you have finished all 30 rows.", "",
             "Fill in ONLY the yellow cells: column G (code, choose from the list) and column H (one short reason).", "",
             "Codes:",
             "E  Separating evidence present: the report contains an observation that points to the labelled part rather than",
             "   the model's choice. The miss is a reasoning error.",
             "M  Missing information: what the report states fits the labelled part and the model's choice (about) equally;",
             "   a further check or fact would be needed to separate them.",
             "K  Knowledge: deciding needs a fact about the machine that is not in the documentation / knowledge pack",
             "   (agent/data/knowledge_pack.txt).",
             "L  Label debatable: the labelled part itself is doubtful (weak or proxy label, or the model's choice is equally",
             "   defensible as the true cause).", "",
             "Rules: judge the first report only, not what you know from the forum thread. If two codes fit, choose the one that",
             "explains the miss best and mention the other in the reason. Row 2 of the sheet 'Coding' is an invented example.",
             "Time: about 1-1.5 hours. When done, save the file and tell Claude."]
    for k, t in enumerate(lines, 1):
        c = ins.cell(k, 1, t); c.font = B if k in (1, 9) else F
    ins.column_dimensions["A"].width = 120
    ws = wb.create_sheet("Coding")
    hdr = ["No", "Case", "First report (what the model saw)", "Labelled faulty part", "Accepted alternatives",
           "Model's first choice", "Your code (E/M/K/L)", "Your reason (one sentence)"]
    for j, h in enumerate(hdr, 1):
        c = ws.cell(1, j, h); c.font = B; c.alignment = W
    ex = ["EX", "example", "The bed does not heat; the display shows 20 C all the time, also when the bed feels warm to the touch.",
          "bed_thermistor", "-", "bed_heater", "E", "Bed feels warm, so the heater works; the reading is wrong -> thermistor."]
    grey = Font(name="Arial", size=10, italic=True, color="808080")
    for j, v in enumerate(ex, 1):
        c = ws.cell(2, j, v); c.font = grey; c.alignment = W
    yellow = PatternFill("solid", start_color="FFFF00")
    dv = DataValidation(type="list", formula1='"E,M,K,L"', allow_blank=True); ws.add_data_validation(dv)
    for k, i in enumerate(sample, 1):
        t, ok, prim = T[i]
        ch = "; ".join(f"{p} ({m})" for _, m, p in sorted(set(firsts[i])))
        row = [k, i, t, prim, ", ".join(sorted(ok - {prim})) or "-", ch, None, None]
        for j, v in enumerate(row, 1):
            c = ws.cell(k + 2, j, v); c.font = F; c.alignment = W
        for j in (7, 8): ws.cell(k + 2, j).fill = yellow
        dv.add(ws.cell(k + 2, 7))
    for col, w in zip("ABCDEFGH", (5, 7, 70, 22, 26, 30, 12, 45)): ws.column_dimensions[col].width = w
    ws.freeze_panes = "C2"; wb.active = 1
    wb.save(XL); print("written", XL, "and", KEY)


def score():
    from openpyxl import load_workbook
    key = {r["id"]: r for r in csv.DictReader(open(KEY, encoding="utf-8"))}
    ws = load_workbook(XL)["Coding"]; rr = {}
    for row in ws.iter_rows(min_row=3, values_only=True):
        if row[1] in key and row[6]: rr[row[1]] = str(row[6]).strip().upper()[:1]
    ids = sorted(rr); n = len(ids); cats = "EMKL"
    po = sum(rr[i] == key[i]["ai_code"] for i in ids) / n
    pe = sum((sum(rr[i] == c for i in ids) / n) * (sum(key[i]["ai_code"] == c for i in ids) / n) for c in cats)
    kap = (po - pe) / (1 - pe) if pe < 1 else 1.0
    L = [f"# Blind second coding (RR) vs AI rater: {n} of {len(key)} cases coded", "",
         f"Agreement {sum(rr[i] == key[i]['ai_code'] for i in ids)}/{n} ({po:.0%}); Cohen's kappa {kap:.2f}", "",
         "| AI \\ RR | " + " | ".join(cats) + " |", "|---|" + "---|" * 4]
    for a in cats: L.append(f"| {a} | " + " | ".join(str(sum(key[i]['ai_code'] == a and rr[i] == b for i in ids)) for b in cats) + " |")
    m_ai = sum(key[i]["ai_code"] == "M" for i in ids); m_rr = sum(rr[i] == "M" for i in ids)
    L += ["", f"Missing information: AI {m_ai}/{n}, RR {m_rr}/{n}.", "", "Disagreements:"]
    L += [f"- {i}: AI {key[i]['ai_code']} ({key[i]['ai_reason']}); RR {rr[i]}" for i in ids if rr[i] != key[i]["ai_code"]]
    txt = "\n".join(L) + "\n"; (D / "blind_agreement.md").write_text(txt, encoding="utf-8"); print(txt)


if __name__ == "__main__":
    {"make": make, "score": score}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: print(__doc__))()
