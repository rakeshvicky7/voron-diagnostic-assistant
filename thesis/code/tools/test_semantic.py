"""Experiment: does meaning-based symptom matching (embeddings) help the symptom graph?

Protocol (same rules as the thesis):
  1. Development cases only (practice + test_A): word matching alone vs + meaning matching at several thresholds.
  2. Pick the best threshold on the development cases.
  3. Run the held-out cases ONCE: word matching alone vs + meaning matching at that threshold.
  4. A few plain-language probes, to see which symptoms each version finds.
No language model is used (STUB=1). Needs Ollama running with nomic-embed-text.

Run in the agent folder:   py -3.12 tools\\test_semantic.py
Writes: eval/semantic_test.md
"""
import os, sys, pathlib, time
os.environ.setdefault("STUB", "1")
A = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(A / "src"))
from fmea import engine as E
from fmea import evaluate as EV

DEV = ("practice", "test_A")
HELD = ("test_B", "test_C", "test_D", "test_E", "test_F", "test_G")
THRESHOLDS = [0.66, 0.70, 0.74, 0.78, 0.82]
PROBES = ["The plastic quits coming out midway and there is a tapping noise near the motor on top",
          "the hot end keeps getting colder and hotter by itself",
          "the machine just dies in the middle of a job",
          "the first layer is good at the front but bad at the back",
          "my prints have strings everywhere like a spider web"]


def score(rows, sem, t=0.72):
    E.SEM_ON, E.SEM_T = sem, t
    n = t1 = t3 = nosym = 0
    for cid, text, ok, prim in rows:
        r = [p for p, _ in E.rank_text(text, 5)]
        n += 1; t1 += r[0] in ok; t3 += any(x in ok for x in r[:3])
        nosym += not any(v > 0 for v in E.link(text).values())
    E.SEM_ON = False
    return n, t1, t3, nosym


def pct(a, n): return f"{100 * a / n:.0f} %"


if __name__ == "__main__":
    sets = EV.load()
    dev = [r for s in DEV for r in sets[s]]
    held = [r for s in HELD if s in sets for r in sets[s]]
    lines = ["# Meaning-based symptom matching: experiment", "", f"Run: {time.strftime('%Y-%m-%d %H:%M')}. No language model. Embedding model: {os.environ.get('EMBED_MODEL', 'nomic-embed-text')}.", ""]

    print("1) development cases:", len(dev))
    lines += ["## 1. Development cases (practice + test_A)", "", "| Version | Cases | Right first | Top 3 | No symptom found |", "|---|---|---|---|---|"]
    n, a, b, z = score(dev, False); base_dev = (a, b)
    lines.append(f"| words only | {n} | {pct(a, n)} | {pct(b, n)} | {z} |"); print(f"   words only        top1 {pct(a, n)} top3 {pct(b, n)}  no symptom {z}")
    best = None
    for t in THRESHOLDS:
        n, a, b, z = score(dev, True, t)
        lines.append(f"| words + meaning, threshold {t} | {n} | {pct(a, n)} | {pct(b, n)} | {z} |"); print(f"   + meaning t={t}  top1 {pct(a, n)} top3 {pct(b, n)}  no symptom {z}")
        if best is None or (a, b) > best[1]: best = (t, (a, b))
    t_best = best[0]
    lines += ["", f"Best threshold on the development cases: **{t_best}** (chosen before looking at the held-out cases).", ""]

    print("2) held-out cases, once:", len(held), "threshold", t_best)
    lines += ["## 2. Held-out cases (run once)", "", "| Version | Cases | Right first | Top 3 | No symptom found |", "|---|---|---|---|---|"]
    n, a, b, z = score(held, False); lines.append(f"| words only | {n} | {pct(a, n)} | {pct(b, n)} | {z} |"); print(f"   words only        top1 {pct(a, n)} top3 {pct(b, n)}  no symptom {z}")
    n, a, b, z = score(held, True, t_best); lines.append(f"| words + meaning (t = {t_best}) | {n} | {pct(a, n)} | {pct(b, n)} | {z} |"); print(f"   + meaning         top1 {pct(a, n)} top3 {pct(b, n)}  no symptom {z}")

    lines += ["", "## 3. Plain-language probes", "", "| Prompt | Words only | Words + meaning |", "|---|---|---|"]
    for p in PROBES:
        E.SEM_ON = False; w = E.link(p); top_w = E.rank_text(p, 1)[0][0] if w else "(follow-up question)"
        E.SEM_ON, E.SEM_T = True, t_best; m = E.link(p); top_m = E.rank_text(p, 1)[0][0] if m else "(follow-up question)"; E.SEM_ON = False
        lines.append(f"| {p} | {', '.join(w) or '-'} → {top_w} | {', '.join(m) or '-'} → {top_m} |")
        print(f"   {p[:60]:60s} words: {list(w)} | +meaning: {list(m)}")
    (A / "eval" / "semantic_test.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\nSaved eval/semantic_test.md")
