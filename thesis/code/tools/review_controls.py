"""Control analyses requested by the examiner review (30 Nov 2026). No language-model calls: saved answers only.
A ledger with one scoring routine (primary-only and with accepted alternatives), split by exposure;
B simple baselines on the same extracted symptoms; C question selection under the internal oracle vs random/fixed order;
D candidate recall vs ranking; E agreement as confidence (coverage, intervals, model families).
Writes eval/review_controls.md and eval/case_ledger.csv
"""
import os, sys, json, csv, random, pathlib, collections, math
os.environ.setdefault("STUB", "1"); os.environ["FMEA_NO_LEARN"] = "1"; os.environ.setdefault("PYTHONHASHSEED", "0")
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import engine as E, evaluate as EV
S = EV.load(); HELD = ("test_B", "test_C", "test_D", "test_E", "test_F", "test_G", "test_H")
G = EV.g_preds()
try: G.update(json.loads((A / "eval/full_test_cache.json").read_text(encoding="utf-8")))
except Exception: pass
RP = {r["id"]: r["R_top3"].split() for r in csv.DictReader(open(A / "eval/reasoner_held_32b.csv", encoding="utf-8"))}
RN = {r["id"]: r["R_top3"].split() for r in csv.DictReader(open(A / "eval/reasoner_held_nopack.csv", encoding="utf-8"))}
Q1 = {r["id"]: r["oneshot_top3"].split() for r in csv.DictReader(open(A / "eval/full_reports_qwen2.5_32b-instruct.csv", encoding="utf-8")) if r["input"] == "opener"}
FACTS = json.loads((A / "eval/thread_facts/all_facts.json").read_text(encoding="utf-8"))

def wilson(k, n, z=1.96):
    if not n: return (0, 0)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)); return (100 * (c - h) / d, 100 * (c + h) / d)
def rk(parts, ok): return next((i + 1 for i, p in enumerate(parts) if p in ok), None)
def graph(text, boost=None): return [p for p, _ in E.rank_text(text, 5, boost)] if boost else [p for p, _ in E.rank_text(text, 5)]

# ---------------- B baselines
PRIOR_PART = collections.defaultdict(float)
for m, md in E.MODES.items(): PRIOR_PART[md["part"]] += md.get("prior", 1.0)
def prior_only(text): return sorted(PRIOR_PART, key=lambda p: -PRIOR_PART[p])
def overlap(text):
    ev = {s for s, c in E.link(text).items() if c > 0}; named = set(E.mentions(text))
    sc = collections.Counter()
    for m, md in E.MODES.items():
        hit = sum(1 for s in ev if md["s"].get(s, 0) >= 0.3)
        sc[md["part"]] = max(sc[md["part"]], hit + (0.5 if md["part"] in named else 0))
    return sorted(PRIOR_PART, key=lambda p: (-sc[p], -PRIOR_PART[p]))

# ---------------- C oracle question selection
def ideal(sid, part):
    p = max((E.p_sym(m, sid) for m in E.MODES if E.MODES[m]["part"] == part), default=0)
    return True if p >= 0.5 else False if p <= 0.12 else None
SYMFREQ = collections.Counter(s for md in E.MODES.values() for s, p in md["s"].items() if p >= 0.3)
def dialogue(text, part, how, seed=0, nq=3):
    ses = E.Session(text); rnd = random.Random(seed)
    for _ in range(nq):
        pm, pp = ses.state(); cand = E.next_question(ses.ev, pm, ses.asked)
        if not cand: break
        if how == "gain": sid = cand[0][2]
        elif how == "random": sid = rnd.choice(cand)[2]
        else: sid = max((c[2] for c in cand), key=lambda s: SYMFREQ[s])        # fixed order: most common symptom first
        ses.answer(sid, ideal(sid, part))
    return list(ses.state()[1])

rows = []
for s in HELD:
    for cid, text, ok, prim in S[s]:
        real = not cid.startswith("C")
        r = {"id": cid, "set": s, "real": real, "exposure": "previously exposed (Study 1)" if s == "test_B" else "new (Study 2)",
             "final_locked": s == "test_H", "thread_facts": cid in FACTS and bool(FACTS[cid].get("facts")), "primary": prim, "accepted": " ".join(sorted(ok))}
        lists = {"graph": graph(text), "prior_only": prior_only(text), "overlap": overlap(text),
                 "graph+G": graph(text, G[cid]) if cid in G else None,
                 "R_pack": RP.get(cid), "R_nopack": RN.get(cid), "oneshot": Q1.get(cid),
                 "graph+R": graph(text, RP[cid][:3]) if cid in RP else None,
                 "oracle_gain": dialogue(text, prim, "gain"), "oracle_fixed": dialogue(text, prim, "fixed")}
        rr = [rk(dialogue(text, prim, "random", sd), ok) for sd in range(5)]
        r["oracle_random_first_share"] = sum(x == 1 for x in rr) / 5; r["oracle_random_top3_share"] = sum(bool(x and x <= 3) for x in rr) / 5
        for k, l in lists.items():
            r[k] = rk(l, ok) if l is not None else ""; r[k + "_primary"] = rk(l, {prim}) if l is not None else ""
            if k in ("graph", "R_pack", "R_nopack", "oneshot"): r[k + "_top3"] = " ".join((l or [])[:3])
        rows.append(r)

def summ(sub, k, strict=False):
    key = k + ("_primary" if strict else ""); v = [r[key] for r in sub if r[key] != ""]; n = len(v)
    if not n: return "-", "-", 0
    a = sum(x == 1 for x in v); b = sum(bool(x and x <= 3) for x in v)
    lo, hi = wilson(a, n)
    return f"{a}/{n} ({100*a/n:.0f}%, {lo:.0f}-{hi:.0f})", f"{b}/{n} ({100*b/n:.0f}%)", n
SUBS = [("All held-out", rows), ("Previously exposed (test_B)", [r for r in rows if r["set"] == "test_B"]),
        ("New Study 2 batches (C-H)", [r for r in rows if r["set"] != "test_B"]), ("Final locked batch (H)", [r for r in rows if r["set"] == "test_H"]),
        ("Real faults only", [r for r in rows if r["real"]]), ("Real with thread facts (86)", [r for r in rows if r["thread_facts"]])]
L = ["# Control analyses for the examiner review", "", "Scoring: one routine (engine.rank_text) for all graph rankings. 'with alt.' = primary or accepted alternative; 'primary' = primary part only. Right first with 95% Wilson interval.", ""]
L += ["## A. Ledger summary: symptom graph and language-model variants by subset", "", "| Subset | Method | Right first (with alt.) | Top 3 (with alt.) | Right first (primary) | Top 3 (primary) |", "|---|---|---|---|---|---|"]
for name, sub in SUBS:
    for k in ("graph", "graph+G", "R_pack", "R_nopack", "graph+R", "oneshot"):
        a, b, n = summ(sub, k); c, d, _ = summ(sub, k, True)
        if n: L.append(f"| {name} | {k} | {a} | {b} | {c} | {d} |")
L += ["", "## B. Simple baselines on the same extracted symptoms (101 held-out)", "", "| Method | Right first | Top 3 |", "|---|---|---|"]
for k, lab in (("prior_only", "Prior only (most common failure parts)"), ("overlap", "Symptom overlap count (no probabilities)"), ("graph", "Symptom graph (Bayes)")):
    a, b, n = summ(rows, k); L.append(f"| {lab} | {a} | {b} |")
L += ["", "## C. Question selection under the internal oracle (3 questions, answers generated from the graph's own links; 101 held-out)", "", "| Question choice | Right first | Top 3 |", "|---|---|---|"]
for k, lab in (("oracle_gain", "Information gain per effort (graph)"), ("oracle_fixed", "Fixed order (most common symptom first)")):
    a, b, n = summ(rows, k); L.append(f"| {lab} | {a} | {b} |")
rf = sum(r["oracle_random_first_share"] for r in rows); rt = sum(r["oracle_random_top3_share"] for r in rows)
L.append(f"| Random among candidate questions (mean of 5 seeds) | {rf:.1f}/101 ({rf:.0f}%) | {rt:.1f}/101 ({rt:.0f}%) |")
# D recall vs ranking (86 cases with all methods)
sub = [r for r in rows if r["oneshot"] != "" and r["R_pack"] != "" and r["R_nopack"] != ""]
L += ["", f"## D. Candidate recall vs ranking ({len(sub)} real held-out cases with every method, with alt.)", "", "| Method | Top 3 contains the part (recall) | Right first | Right first given in top 3 (ranking) |", "|---|---|---|---|"]
for k in ("graph", "oneshot", "R_pack", "R_nopack"):
    v = [r[k] for r in sub]; t3 = sum(bool(x and x <= 3) for x in v); f1 = sum(x == 1 for x in v)
    L.append(f"| {k} | {t3}/{len(v)} ({100*t3/len(v):.0f}%) | {f1}/{len(v)} ({100*f1/len(v):.0f}%) | {f1}/{t3} ({100*f1/max(t3,1):.0f}%) |")
gain = sum(1 for r in sub if r["R_pack"] == 1 and r["oneshot"] != 1); loss = sum(1 for r in sub if r["oneshot"] == 1 and r["R_pack"] != 1)
L.append(f"\nOne call vs three-step arm R (both with the knowledge pack), same {len(sub)} cases: arm R right first where one call was not: {gain}; the reverse: {loss}.")
# E agreement
def first(r, k): x = r[k + "_top3"].split(); return x[0] if x else None
L += ["", "## E. Agreement as a confidence signal (86 cases)", "", "| Rule | Coverage (cases answered) | Right among answered (95% CI) | Right among the rest |", "|---|---|---|---|"]
for lab, keys, need in (("3 or 4 of 4 agree (graph + three Qwen 32B variants)", ("graph", "oneshot", "R_pack", "R_nopack"), 3),
                        ("Graph and Qwen one call agree (two model families)", ("graph", "oneshot"), 2)):
    ans = []; rest = []
    for r in sub:
        fs = [first(r, k) for k in keys]; c = collections.Counter(f for f in fs if f); top, n = c.most_common(1)[0] if c else (None, 0)
        ok = set(r["accepted"].split())
        (ans if n >= need else rest).append(top in ok if top else False)
    lo, hi = wilson(sum(ans), len(ans))
    L.append(f"| {lab} | {len(ans)}/{len(sub)} ({100*len(ans)/len(sub):.0f}%) | {sum(ans)}/{len(ans)} ({100*sum(ans)/max(len(ans),1):.0f}%, {lo:.0f}-{hi:.0f}) | {sum(rest)}/{len(rest)} ({100*sum(rest)/max(len(rest),1):.0f}%) |")
(A / "eval/review_controls.md").write_text("\n".join(L) + "\n", encoding="utf-8")
with open(A / "eval/case_ledger.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, list(rows[0])); w.writeheader(); w.writerows(rows)
print("\n".join(L))
