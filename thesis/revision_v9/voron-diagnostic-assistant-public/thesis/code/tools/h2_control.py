"""Follow-up control for H2 (does organising the facts as component cards matter?), added after the examiner review.

Arm C  : the 28 component cards (one passage per component), as in Study 1.
Arm CF : exactly the same lines as the cards, each line its own passage prefixed with its component ("flat facts").
         Same model, prompt, tools, output rules and cases; the text returned per search is capped at the length
         that arm C returns for the same query, so both arms see the same amount of text.
Both arms are run NOW, in the same session, so that software and model versions are identical.

Pre-registered (eval/h2_control_prereg.md, written before the first run):
  primary endpoint   strict top-3 (primary part among the first three), CF vs C, exact McNemar, two-sided
  secondary          top-3 with accepted alternatives; top-1
Run in the agent folder (Ollama running, qwen2.5:7b-instruct):   py -3.12 tools\\h2_control.py
It resumes if interrupted. About 2-4 hours on the laptop. Writes eval/h2_control_raw_C.jsonl, eval/h2_control_raw_CF.jsonl and eval/h2_control.md.
"""
import sys, json, math, time, pathlib
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from run_eval import cases
from agent import diagnose
from tools import Toolbox
from config import LLM_MODEL, STUB
def OUTF(arm): return A / "eval" / (f"h2_control_raw_{arm}{'_stub' if STUB else ''}.jsonl")   # one file per arm (arms may run in parallel)
REP = A / "eval" / ("h2_control_stub.md" if STUB else "h2_control.md")

def mcnemar(b, c):
    n = b + c; k = min(b, c)
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)

def wilson(k, n, z=1.96):
    if n == 0: return (0.0, 0.0)
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)

def newcombe_paired(a, b, c, d):
    """95% CI for the difference of paired proportions p1 - p2 (Newcombe 1998, method 10). a: both right,
    b: first only, c: second only, d: neither."""
    n = a + b + c + d; p1 = (a + b) / n; p2 = (a + c) / n
    l1, u1 = wilson(a + b, n); l2, u2 = wilson(a + c, n)
    den = (a + b) * (c + d) * (a + c) * (b + d)
    phi = 0.0 if den == 0 else (a * d - b * c) / math.sqrt(den)
    dl = math.sqrt(max(0, (p1 - l1) ** 2 - 2 * phi * (p1 - l1) * (u2 - p2) + (u2 - p2) ** 2))
    du = math.sqrt(max(0, (u1 - p1) ** 2 - 2 * phi * (u1 - p1) * (p2 - l2) + (p2 - l2) ** 2))
    return (p1 - p2 - dl, p1 - p2 + du)

def run(arms):
    C = cases()
    for arm in arms:
        OUT = OUTF(arm)
        done = {(j["arm"], j["case"]) for j in map(json.loads, open(OUT))} if OUT.exists() else set()
        tb = Toolbox(arm)
        for c in C:
            if (arm, c["id"]) in done: continue
            t = time.time(); r = None
            for attempt in (1, 2):
                try: r = diagnose(c["symptom"], arm, tb); break
                except Exception as e: print(arm, c["id"], "failed:", e); time.sleep(20)
            if r is None: continue
            ids = [x["component_id"] for x in r["candidates"]]
            rec = {"arm": arm, "case": c["id"], "model": LLM_MODEL, "pred": ids, "primary": c["primary"], "ok": sorted(c["ok"]),
                   "top1": bool(ids) and ids[0] == c["primary"], "strict3": c["primary"] in ids[:3], "top3": any(i in c["ok"] for i in ids[:3]),
                   "valid": bool(ids), "secs": round(time.time() - t, 1), "trace": r["trace"]}
            open(OUT, "a").write(json.dumps(rec) + "\n")
            print(arm, c["id"], ids, "strict3" if rec["strict3"] else ("top3" if rec["top3"] else "miss"))

def report():
    R = {}
    for arm in ("C", "CF"):
        if OUTF(arm).exists():
            for j in map(json.loads, open(OUTF(arm))): R[(j["arm"], j["case"])] = j
    ids = sorted({k[1] for k in R if ("C", k[1]) in R and ("CF", k[1]) in R})
    if not ids: print("report: both arms are needed (run the other arm, then --report)"); return
    L = [f"# H2 control: component cards (C) vs the same facts as flat passages (CF)", "",
         f"Model {LLM_MODEL}; {len(ids)} paired cases (Study 1 test set); both arms run in the same session. Pre-registration: eval/h2_control_prereg.md.", "",
         "| Endpoint | C | CF | C only / CF only | exact McNemar p | CF - C (95% CI, Newcombe) |", "|---|---|---|---|---|---|"]
    for key, lab in (("strict3", "**Top-3, primary only (primary endpoint)**"), ("top3", "Top-3 with accepted alternatives"), ("top1", "Top-1 (primary)")):
        a = b = c = d = 0
        for i in ids:
            x, y = R[("C", i)][key], R[("CF", i)][key]
            a += x and y; b += x and not y; c += y and not x; d += (not x) and (not y)
        n = len(ids); lo, hi = newcombe_paired(a, c, b, d) if n else (0, 0)   # CF - C: first = CF
        L.append(f"| {lab} | {a + b}/{n} | {a + c}/{n} | {b} / {c} | {mcnemar(b, c):.3f} | {100 * (c - b) / n:+.1f} pts ({100 * lo:+.1f} to {100 * hi:+.1f}) |")
    inv = {arm: sum(1 for i in ids if not R[(arm, i)]["valid"]) for arm in ("C", "CF")}
    L += ["", f"Answers without a valid component id: C {inv['C']}, CF {inv['CF']}.",
          "", "Reading: a difference near zero means that, with identical content, organising the facts by component did not change accuracy;",
          "a clear advantage for C would support H2 (structure matters beyond content)."]
    REP.write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L))

if __name__ == "__main__":
    # --arms C   or   --arms CF   runs one arm only (two GPUs: one process per arm); default both. --report only rebuilds the report.
    arms = sys.argv[sys.argv.index("--arms") + 1].split(",") if "--arms" in sys.argv else ["C", "CF"]
    if "--report" not in sys.argv: run(arms)
    report()
