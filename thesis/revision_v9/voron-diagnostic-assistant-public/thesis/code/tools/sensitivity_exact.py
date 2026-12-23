"""Sensitivity check: how much do the results depend on the exact probability numbers in the symptom graph?

The 348 symptom probabilities P(symptom | failure mode) and the 67 priors were estimated (expert judgement with AI help).
Here they are disturbed on purpose and the evaluation is repeated (symptom graph only, no language model):
  noise 30 % / 50 %   every number multiplied by a random factor (0.7-1.3 / 0.5-1.5), 50 runs each
  two levels          every P becomes 0.7 (if >= 0.5) or 0.3; priors unchanged
  equal priors        every failure mode equally common a priori (only the symptom links count)
  structure only      every P = 0.7 and equal priors: only WHICH symptom belongs to WHICH failure mode is kept
If accuracy barely changes, the conclusions do not rest on the exact estimates but on the structure of the knowledge.
Run:  py -3.12 tools\\sensitivity.py        -> eval/sensitivity.md
"""
import os, sys, random, statistics, pathlib, copy
os.environ.setdefault("STUB", "1"); os.environ.setdefault("PYTHONHASHSEED", "0")
A = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / "src"))
from fmea import engine as E, evaluate as EV

SETS = {"development (43)": ("practice", "test_A"), "held-out (101)": ("test_B", "test_C", "test_D", "test_E", "test_F", "test_G", "test_H")}
DATA = EV.load()
CASES = {k: [r for s in v for r in DATA[s]] for k, v in SETS.items()}
EV_CACHE = {cid: (E.link(t), E.mentions(t)) for k in CASES for cid, t, ok, p in CASES[k]}   # reading does not change
ORIG_S = {m: dict(E.MODES[m]["s"]) for m in E.MODES}
ORIG_PRIOR = {m: E.MODES[m].get("prior", 1.0) for m in E.MODES}


def set_numbers(s_map, prior_map):
    for m in E.MODES: E.MODES[m]["s"] = s_map[m]
    pt = {}
    for m in E.MODES: pt[E.MODES[m]["part"]] = pt.get(E.MODES[m]["part"], 0) + prior_map[m]
    for m in E.MODES: E.PRIOR[m] = prior_map[m] / pt[E.MODES[m]["part"]]


def score():
    out = {}
    for k, rows in CASES.items():
        t1 = t3 = 0
        for cid, text, ok, prim in rows:
            ev, named = EV_CACHE[cid]; _, pp = E.posterior(ev, named=named); r = list(pp)[:3]
            t1 += r[0] == prim; t3 += prim in r      # EXACT scoring (primary part only)
        out[k] = (100 * t1 / len(rows), 100 * t3 / len(rows))
    return out


def clip(p): return min(0.97, max(0.03, p))


def noisy(level, rnd):
    s = {m: {sid: clip(p * rnd.uniform(1 - level, 1 + level)) for sid, p in ORIG_S[m].items()} for m in ORIG_S}
    pr = {m: ORIG_PRIOR[m] * rnd.uniform(1 - level, 1 + level) for m in ORIG_PRIOR}
    return s, pr


L = ["# Sensitivity of the symptom graph to its probability estimates (exact scoring)", "",
     "EXACT scoring (primary part only; added 13 Dec 2026 for the reviewers). Symptom graph only (word reading, no language model). Exact first / exact top 3 in %. Noise rows: mean and range over 50 runs.", "",
     "| Variant | " + " | ".join(f"{k}: right first | {k}: top 3" for k in SETS) + " |", "|---|" + "---|---|" * len(SETS)]
set_numbers(ORIG_S, ORIG_PRIOR); base = score()
L.append("| Original estimates (thesis) | " + " | ".join(f"{base[k][0]:.0f} | {base[k][1]:.0f}" for k in SETS) + " |")
for level in (0.3, 0.5):
    rnd = random.Random(42); runs = []
    for _ in range(50):
        set_numbers(*noisy(level, rnd)); runs.append(score())
    cells = []
    for k in SETS:
        for i in (0, 1):
            v = [r[k][i] for r in runs]; cells.append(f"{statistics.mean(v):.0f} ({min(v):.0f}-{max(v):.0f})")
    L.append(f"| Random noise +/-{int(level * 100)} % on every number | " + " | ".join(cells) + " |")
variants = {
    "Two levels only (0.7 / 0.3)": ({m: {s: (0.7 if p >= 0.5 else 0.3) for s, p in ORIG_S[m].items()} for m in ORIG_S}, ORIG_PRIOR),
    "Equal priors": (ORIG_S, {m: 1.0 for m in ORIG_PRIOR}),
    "Structure only (all P = 0.7, equal priors)": ({m: {s: 0.7 for s in ORIG_S[m]} for m in ORIG_S}, {m: 1.0 for m in ORIG_PRIOR}),
}
for name, (s, pr) in variants.items():
    set_numbers(s, pr); r = score(); L.append(f"| {name} | " + " | ".join(f"{r[k][0]:.0f} | {r[k][1]:.0f}" for k in SETS) + " |")
set_numbers(ORIG_S, ORIG_PRIOR)
(A / "eval/sensitivity_exact.md").write_text("\n".join(L) + "\n", encoding="utf-8"); print("\n".join(L))
