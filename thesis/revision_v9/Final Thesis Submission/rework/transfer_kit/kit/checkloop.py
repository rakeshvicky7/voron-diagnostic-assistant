"""Check-loop experiment (machine-independent). Reproduces the Voron steps 4-6 and runs the same protocol on a new machine.

Inputs
  --fmea      python package name of the machine's failure model (folder next to this file), e.g. fmea_voron_reference
  --cases     JSON {case_id: {"split": "dev"|"held", "text": first owner report, "primary": confirmed part id,
                              "ok": [accepted part ids, incl. primary], "llm_top3": [optional: LLM final top 3]}}
  --shortlists JSON {case_id: [LLM candidate part ids, in the LLM's order]}   (from shortlist_llm.py)
  --out       output folder
Stages (run in this order; 'held' must be run ONCE, after 'dev' has fixed the design and protocol.md is locked)
  coverage    how often the confirmed part is on each shortlist (dev and held)          [step 4]
  dev         choose prior weighting and history strength on dev only                 [steps 5, 6]
  held        run the fixed design once on held-out, all answer scenarios, paired test [steps 5, 6]
  diag        why the held-out misses remain                                           [step 5]
Answers are SIMULATED from the failure model given the confirmed part (simulated technician). This is an upper bound:
the same failure model chooses, simulates and interprets the checks. Report it as such.
"""
import os, sys, json, random, argparse, importlib, collections
from math import comb
os.environ.setdefault("F_KB", "py")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)

ap = argparse.ArgumentParser()
ap.add_argument("stage", choices=["coverage", "dev", "held", "diag"])
ap.add_argument("--fmea", required=True); ap.add_argument("--cases", required=True); ap.add_argument("--shortlists", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--k_checks", type=int, default=3); ap.add_argument("--m5_add", type=int, default=3)
ap.add_argument("--prior", default=None, help="fix the prior (m5|rank|mix); default: read from out/design.json written by 'dev'")
ap.add_argument("--beta", type=float, default=None, help="history strength; default: read from out/design.json")
ap.add_argument("--reps", type=int, default=50)
A = ap.parse_args()
E = importlib.import_module(A.fmea + ".engine")
C = json.load(open(A.cases, encoding="utf-8")); SLL = json.load(open(A.shortlists, encoding="utf-8"))
os.makedirs(A.out, exist_ok=True)
DEV = [c for c in C if C[c]["split"] == "dev"]; HELD = [c for c in C if C[c]["split"] == "held"]
PARTS = sorted({m["part"] for m in E.MODES.values()})
LOG = []
def P(s=""): print(s); LOG.append(s)

# ------------------------------------------------------------------ shortlist and prior
_M5 = {}
def m5(c, k):
    if c not in _M5: _M5[c] = [p for p, _ in E.rank_text(C[c]["text"], len(PARTS))]
    return _M5[c][:k]
def llm(c): return [p for p in SLL.get(c, []) if p in PARTS]
def shortlist(c): return list(dict.fromkeys(llm(c) + m5(c, A.m5_add)))

HIST = {"freq": None, "beta": 0.0}
def freq_from(cases, alpha=1.0):
    cnt = collections.Counter(C[c]["primary"] for c in cases)
    return {p: (cnt[p] + alpha) / (len(cases) + alpha * len(PARTS)) for p in PARTS}

def prior(c, cands, mode):
    text = C[c]["text"]; ev = E.link(text); pm, _ = E.posterior(ev, named=E.mentions(text)); q = llm(c); out = {}
    for p in cands:
        ms = {m: v for m, v in pm.items() if E.MODES[m]["part"] == p}
        if not ms or sum(ms.values()) == 0: ms = {m: 1e-6 for m in E.MODES if E.MODES[m]["part"] == p}
        tot = sum(ms.values())
        for m, v in ms.items():
            if mode == "m5": w = tot
            elif mode == "rank": w = 1.0 / (cands.index(p) + 1)
            else: w = 0.5 * tot + 0.5 * (1.0 / ((q.index(p) + 1) if p in q else 4))     # mix
            out[m] = w * v / tot
    if HIST["beta"] and HIST["freq"]:
        out = {m: v * HIST["freq"][E.MODES[m]["part"]] ** HIST["beta"] for m, v in out.items()}
    z = sum(out.values()); return {m: v / z for m, v in out.items()}, ev, pm

def part_rank(pm):
    d = collections.Counter()
    for m, v in pm.items(): d[E.MODES[m]["part"]] += v
    return [p for p, _ in d.most_common()]

def pyes_true(pmfull, truth, sid):
    ms = {m: v for m, v in pmfull.items() if E.MODES[m]["part"] == truth}
    if not ms or sum(ms.values()) == 0: ms = {m: 1.0 for m in E.MODES if E.MODES[m]["part"] == truth}
    z = sum(ms.values()); return sum(v / z * E.p_sym(m, sid) for m, v in ms.items())

def choose(pm, ev, asked):
    best = None
    for sid, (q, how, _) in E.S.items():
        if how == "context" or sid in ev or sid in asked: continue
        g = E.question_gain(sid, pm)
        if g < 0.05: continue
        sc = g / E.COST.get(how, 1.0)
        if best is None or sc > best[0]: best = (sc, sid)
    return None if best is None else best[1]

def update(pm, sid, yes):
    a = E.YES_CONF if yes else E.NO_CONF
    out = {m: v * (a * (E.p_sym(m, sid) if yes else 1 - E.p_sym(m, sid)) + (1 - a) * 0.5) for m, v in pm.items()}
    z = sum(out.values()); return {m: v / z for m, v in out.items()}

def run_case(c, pmode, amode="det", err=0.0, rng=None, verify=False, K=None):
    K = A.k_checks if K is None else K; rng = rng or random.Random(0)
    truth = C[c]["primary"]; cands = shortlist(c); pm, ev, pmfull = prior(c, cands, pmode); asked = []; reads = 0
    for _ in range(K):
        sid = choose(pm, ev, asked)
        if sid is None: break
        asked.append(sid); py = pyes_true(pmfull, truth, sid)
        real = (py >= 0.5) if amode == "det" else (rng.random() < py)
        def read():
            nonlocal reads; reads += 1; return (not real) if rng.random() < err else real
        a = read()
        if verify:
            b = read()
            if a != b: a = read()
        pm = update(pm, sid, a)
    rk = part_rank(pm)
    return dict(first=rk[0] == truth, top3=truth in rk[:3], acc=rk[0] in C[c]["ok"], checks=len(asked), reads=reads,
                lead=rk[0], asked=asked, cands=cands)

def evaluate(cases, pmode, reps=1, K=None, **kw):
    t = collections.Counter()
    for r in range(reps):
        rng = random.Random(1000 + r)
        for c in cases:
            x = run_case(c, pmode, rng=rng, K=K, **kw)
            for k in ("first", "top3", "acc", "reads"): t[k] += x[k]
    return {k: t[k] / reps for k in ("first", "top3", "acc", "reads")}

def mcnemar(b, c):
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)

def baseline(cases):
    # a case where the LLM gave no answer counts as a miss (as in the thesis)
    return (sum((C[c].get("llm_top3") or [])[:1] == [C[c]["primary"]] for c in cases),
            sum(C[c]["primary"] in (C[c].get("llm_top3") or [])[:3] for c in cases), len(cases))

# ------------------------------------------------------------------ stages
P(f"# {A.stage}  (fmea={A.fmea}, dev={len(DEV)}, held={len(HELD)}, parts={len(PARTS)}, modes={len(E.MODES)}, symptoms={len(E.S)})")
if A.stage == "coverage":
    lists = {"LLM candidates": llm, f"failure model top {A.m5_add}": lambda c: m5(c, A.m5_add),
             "failure model top 5": lambda c: m5(c, 5), f"LLM candidates + failure model top {A.m5_add} (used)": shortlist}
    P("| Shortlist | Dev exact | Dev accepted | Held exact | Held accepted | Mean size (held) |"); P("|---|---|---|---|---|---|")
    for n, f in lists.items():
        r = lambda cs: (sum(C[c]["primary"] in f(c) for c in cs), sum(any(p in f(c) for p in C[c]["ok"]) for c in cs))
        d, h = r(DEV), r(HELD); sz = sum(len(f(c)) for c in HELD) / max(1, len(HELD))
        P(f"| {n} | {d[0]}/{len(DEV)} | {d[1]} | {h[0]}/{len(HELD)} | {h[1]} | {sz:.1f} |")

elif A.stage == "dev":
    P("## Prior weighting (reliable answers, no error)"); best = None
    for pm_ in ["m5", "rank", "mix"]:
        row = [evaluate(DEV, pm_, K=k)["first"] for k in range(A.k_checks + 1)]
        P(f"prior={pm_}: right first after 0..{A.k_checks} checks = {[int(x) for x in row]} / {len(DEV)}")
        if best is None or row[-1] > best[1]: best = (pm_, row[-1])
    pmode = best[0]; P(f"chosen prior = {pmode}")
    P("## History strength (leave-one-out on dev)"); bb = None
    for beta in [0.0, 0.25, 0.5, 1.0]:
        s = 0
        for c in DEV:
            HIST.update(beta=beta, freq=freq_from([d for d in DEV if d != c])); s += run_case(c, pmode)["first"]
        P(f"beta={beta}: dev first {s}/{len(DEV)}")
        if bb is None or s > bb[1]: bb = (beta, s)
    P(f"chosen beta = {bb[0]}")
    json.dump({"prior": pmode, "beta": bb[0], "k_checks": A.k_checks, "m5_add": A.m5_add}, open(os.path.join(A.out, "design.json"), "w"), indent=1)

elif A.stage in ("held", "diag"):
    d = json.load(open(os.path.join(A.out, "design.json"))) if os.path.exists(os.path.join(A.out, "design.json")) else {}
    pmode = A.prior or d.get("prior", "mix"); beta = A.beta if A.beta is not None else d.get("beta", 0.0)
    HIST.update(beta=beta, freq=freq_from(DEV)); P(f"design: prior={pmode}, beta={beta}, checks={A.k_checks}")
    if A.stage == "held":
        bf, bt, n = baseline(HELD); P(f"Baseline LLM final top 3 (no checks): first {bf}/{n}, top3 {bt}/{n}")
        P("| Scenario | Held first | Held top 3 | Held accepted first | readings/case |"); P("|---|---|---|---|---|")
        for name, kw in [("Reliable answers, read once", dict()),
                         ("10% reading error, read once", dict(err=0.1, reps=A.reps)),
                         ("10% reading error, read twice (+third)", dict(err=0.1, verify=True, reps=A.reps)),
                         ("20% reading error, read twice (+third)", dict(err=0.2, verify=True, reps=A.reps)),
                         ("Symptom shows only sometimes, 10% error, read twice", dict(amode="samp", err=0.1, verify=True, reps=A.reps))]:
            r = evaluate(HELD, pmode, **kw); n_ = len(HELD)
            P(f"| {name} | {r['first']:.1f}/{n_} | {r['top3']:.1f} | {r['acc']:.1f} | {r['reads']/n_:.1f} |")
        g = l = 0
        for c in HELD:
            x = run_case(c, pmode)["first"]; b = (C[c].get("llm_top3") or [])[:1] == [C[c]["primary"]]
            g += x and not b; l += b and not x
        P(f"Paired vs LLM baseline (reliable answers): gained {g}, lost {l}, exact McNemar p = {mcnemar(g, l):.2g}")
    else:
        cat = collections.Counter(); ex = collections.defaultdict(list)
        for c in HELD:
            x = run_case(c, pmode); t = C[c]["primary"]
            if x["first"]: continue
            if t not in x["cands"]: k = "1 right part not on shortlist"
            elif x["lead"] in C[c]["ok"]: k = "2 leader is an accepted alternative"
            elif x["checks"] < A.k_checks: k = "3 ran out of useful checks"
            else:
                pmf = prior(c, x["cands"], pmode)[2]
                same = all((pyes_true(pmf, t, s) >= .5) == (pyes_true(pmf, x["lead"], s) >= .5) for s in x["asked"])
                k = "4 checks asked could not separate truth from leader" if same else "5 checks separated them, prior/update still favoured leader"
            cat[k] += 1; ex[k].append(c)
        P("| Reason | Cases | Examples |"); P("|---|---|---|")
        for k in sorted(cat): P(f"| {k} | {cat[k]} | {', '.join(ex[k][:10])} |")
open(os.path.join(A.out, f"{A.stage}.md"), "w", encoding="utf-8").write("\n".join(LOG) + "\n")
