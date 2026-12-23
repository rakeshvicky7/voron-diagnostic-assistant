"""Second, independent AI reviewer for the answer labels (Gemini, free web version) + agreement statistics.

  py -3.12 tools\\second_reviewer.py make     -> Downloads\\gemini_review\\batch_1..3.txt (blind: case text + part list only)
  (paste each batch into gemini.google.com, save each answer as answer_1..3.txt in the same folder)
  py -3.12 tools\\second_reviewer.py score    -> eval/second_reviewer.md

Agreement with the answer labels: Gemini's first choice is in the label's accepted parts (primary or acceptable), and
Cohen's kappa on the primary part (31 categories, chance agreement from both raters' label frequencies). Cases are given
shuffled with neutral ids (Q001...), so the set and id give nothing away. Gemini also says "unclear" when the message cannot
be decided; those cases are reported separately (they point to cases that are hard or under-specified, not to wrong labels).
"""
import os, sys, csv, json, random, pathlib, collections, sqlite3
os.environ.setdefault("STUB", "1"); os.environ["FMEA_NO_LEARN"] = "1"
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import evaluate as EV
OUT = pathlib.Path(os.environ.get("REVIEW_DIR", pathlib.Path.home() / "Downloads" / "gemini_review"))
SETS = ("practice", "test_A", "test_B", "test_C", "test_D", "test_E", "test_F", "test_G", "test_H")
BATCH = 50

def cases():
    S = EV.load(); rows = [(s, cid, t, ok, prim) for s in SETS for cid, t, ok, prim in S[s]]
    random.Random(7).shuffle(rows)
    return {f"Q{i:03d}": r for i, r in enumerate(rows, 1)}

def parts():
    con = sqlite3.connect(A / "data/voron_knowledge.db")
    return con.execute("SELECT id, name, subsystem FROM parts ORDER BY id").fetchall()

HEAD = """You are an experienced Voron 0.2 (small CoreXY 3D printer, Klipper firmware) technician.
Below are short fault reports from users. For EACH report decide which PART is most likely the root cause of the fault
(the part that has to be fixed, adjusted or replaced), using only the report text and your own knowledge.
Choose only from this list of part ids:
{parts}

Answer ONLY with CSV lines, no other text, exactly in this format (one line per report, all {n} reports):
id,choice_1,choice_2,choice_3,confidence
- choice_1 = most likely part id, choice_2 and choice_3 = next most likely (may be empty)
- confidence = high, medium or low
- if the report cannot be decided at all, write: id,unclear,,,low

Reports:
"""

def make():
    OUT.mkdir(parents=True, exist_ok=True); C = cases(); P = parts()
    plist = "\n".join(f"  {pid} ({name}; {sub})" for pid, name, sub in P)
    ids = list(C)
    for b in range(0, len(ids), BATCH):
        chunk = ids[b:b + BATCH]
        txt = HEAD.format(parts=plist, n=len(chunk)) + "\n".join(f"{q}: {C[q][2]}" for q in chunk) + "\n"
        (OUT / f"batch_{b // BATCH + 1}.txt").write_text(txt, encoding="utf-8")
    key = {q: {"set": s, "case": cid, "primary": prim, "accepted": sorted(ok)} for q, (s, cid, t, ok, prim) in C.items()}
    (A / "evaluation/second_reviewer_key.json").write_text(json.dumps(key, indent=1), encoding="utf-8")
    print(f"{len(ids)} cases -> {OUT} ({-(-len(ids) // BATCH)} batches); key in evaluation/second_reviewer_key.json")

def kappa(a, b):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = collections.Counter(a), collections.Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n / n
    return (po - pe) / (1 - pe), po, pe

def score():
    key = json.loads((A / "evaluation/second_reviewer_key.json").read_text(encoding="utf-8"))
    valid = {p for p, _, _ in parts()}; ans = {}
    for f in sorted(OUT.glob("answer_*.txt")):
        for line in f.read_text(encoding="utf-8").splitlines():
            c = [x.strip().strip('`"') for x in line.split(",")]
            if len(c) >= 2 and c[0] in key: ans[c[0]] = c[1:5] + [""] * (5 - len(c))
    missing = [q for q in key if q not in ans]
    rows = []; unclear = []
    for q, k in key.items():
        if q not in ans: continue
        ch = [x for x in ans[q][:3] if x]; conf = ans[q][3] if len(ans[q]) > 3 else ""
        if not ch or ch[0] == "unclear" or ch[0] not in valid: unclear.append(q); continue
        rows.append({"q": q, **k, "g1": ch[0], "g3": ch, "conf": conf,
                     "first_ok": ch[0] in k["accepted"], "top3_ok": any(x in k["accepted"] for x in ch)})
    n = len(rows)
    if not n: sys.exit(f"No usable answers found in {OUT}\\answer_*.txt (files empty or not in 'Q001,part,part,part,confidence' format).")
    kap, po, pe = kappa([r["primary"] for r in rows], [r["g1"] for r in rows])
    f = lambda c, m: f"{c}/{m} ({100 * c / m:.0f} %)" if m else "-"
    L = ["# Second, independent AI reviewer (Gemini) on the answer labels", "",
         f"{len(key)} cases given blind and shuffled; {len(ans)} answered; {len(unclear)} marked unclear or invalid; {len(missing)} missing.", "",
         "| Measure | Value |", "|---|---|",
         f"| Gemini first choice is an accepted answer | {f(sum(r['first_ok'] for r in rows), n)} |",
         f"| An accepted answer in Gemini's top 3 | {f(sum(r['top3_ok'] for r in rows), n)} |",
         f"| Exact agreement on the primary part | {po * 100:.0f} % |",
         f"| Cohen's kappa, primary part (chance agreement {pe * 100:.0f} %) | {kap:.2f} |", "",
         "Kappa reading (Landis and Koch): 0.61-0.80 substantial, above 0.80 almost perfect.", "",
         "| Case set | n | First choice accepted | Top 3 |", "|---|---|---|---|"]
    for s in SETS:
        v = [r for r in rows if r["set"] == s]
        if v: L.append(f"| {s} | {len(v)} | {f(sum(r['first_ok'] for r in v), len(v))} | {f(sum(r['top3_ok'] for r in v), len(v))} |")
    for c in ("high", "medium", "low"):
        v = [r for r in rows if r["conf"] == c]
        if v: L.append(f"| Gemini confidence {c} | {len(v)} | {f(sum(r['first_ok'] for r in v), len(v))} | {f(sum(r['top3_ok'] for r in v), len(v))} |")
    dis = [r for r in rows if not r["top3_ok"]]
    L += ["", f"## Disagreements to check against the source thread ({len(dis)}: no accepted part in Gemini's top 3)", "",
          "| Review id | Case | Label (primary) | Gemini top 3 | Confidence | Decision after checking |", "|---|---|---|---|---|---|"]
    L += [f"| {r['q']} | {r['set']} {r['case']} | {r['primary']} | {' '.join(r['g3'])} | {r['conf']} | |" for r in dis]
    if unclear: L += ["", "Unclear / invalid: " + ", ".join(f"{q} ({key[q]['set']} {key[q]['case']})" for q in unclear)]
    (A / "eval/second_reviewer.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    with open(A / "eval/second_reviewer.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["q", "set", "case", "primary", "accepted", "gemini_top3", "confidence", "first_ok", "top3_ok"])
        for r in rows: w.writerow([r["q"], r["set"], r["case"], r["primary"], " ".join(r["accepted"]), " ".join(r["g3"]), r["conf"], r["first_ok"], r["top3_ok"]])
    print("\n".join(L))

if __name__ == "__main__":
    (score if "score" in sys.argv else make)()
