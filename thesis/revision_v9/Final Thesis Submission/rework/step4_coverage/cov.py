"""Step 4: shortlist coverage for Qwen3.5 27B (offline, saved outputs only).
Question: how often is the confirmed part on the shortlist that the check loop would start from?
Truth: 'primary' (confirmed part). Also reported: any accepted part ('ok').
Development = practice + test_A (43); held-out = other test sets (101). Same split as step 1.
"""
import os as _os
_ROOT = _os.environ.get("THESIS_ROOT", _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "..")))  # folder that contains "Final Thesis Submission"
import json, sys, statistics as st
R = _ROOT + ""
sys.path.insert(0, R + "/agent/src")
from fmea import engine as E

D = json.load(open(R + "/Final Thesis Submission/rework/step1_combining/all_cfg.json"))
held = [c for c, d in D.items() if d['set'].startswith('test_') and d['set'] != 'test_A']
dev = [c for c in D if c not in held]

def load_steps(p):
    out = {}
    for line in open(p):
        x = json.loads(line)
        parts = []
        for cnd in x['steps']['analyse'].get('candidates', []) or []:
            m = E.MODES.get(cnd.get('mode'))
            if m and m['part'] not in parts:
                parts.append(m['part'])
        out[x['id']] = parts
    return out

INIT = {}
INIT.update(load_steps(R + "/agent/eval/study_llm/C_repeats/eval/reasoner_steps_dev_s1_rep1.jsonl"))
INIT.update(load_steps(R + "/agent/eval/R_held_qwen35/reasoner_steps_held_qwen35.jsonl"))

def m5(c, k):
    return [p[0] if isinstance(p, list) else p for p in D[c]['M5'][:k]]

def uniq(*ls):
    o = []
    for l in ls:
        for p in l:
            if p not in o: o.append(p)
    return o

SL = {
    "Q27 single call, top 3":            lambda c: D[c]['Q27'][:3],
    "M7 (3 steps), final top 3":         lambda c: D[c]['M7'][:3],
    "M7 initial candidates (analyse)":   lambda c: INIT.get(c, []),
    "M5 top 3":                          lambda c: m5(c, 3),
    "M5 top 5":                          lambda c: m5(c, 5),
    "Q27 top 3 + M5 top 3":              lambda c: uniq(D[c]['Q27'][:3], m5(c, 3)),
    "M7 initial + M5 top 3":             lambda c: uniq(INIT.get(c, []), m5(c, 3)),
    "M7 initial + Q27 top 3 + M5 top 3": lambda c: uniq(INIT.get(c, []), D[c]['Q27'][:3], m5(c, 3)),
    "M7 initial + Q27 top 3 + M5 top 5": lambda c: uniq(INIT.get(c, []), D[c]['Q27'][:3], m5(c, 5)),
}

def row(f, cases):
    ex = sum(D[c]['primary'] in f(c) for c in cases)
    acc = sum(any(p in f(c) for p in D[c]['ok']) for c in cases)
    size = st.mean(len(f(c)) for c in cases)
    return ex, acc, size

missing = [c for c in D if c not in INIT]
lines = [f"cases without saved M7 candidates: {missing}", "",
         "| Shortlist | Dev exact (43) | Dev accepted | Held exact (101) | Held accepted | Mean size (held) |",
         "|---|---|---|---|---|---|"]
for n, f in SL.items():
    a = row(f, dev); b = row(f, held)
    lines.append(f"| {n} | {a[0]} | {a[1]} | {b[0]} | {b[1]} | {b[2]:.1f} |")
print("\n".join(lines))
json.dump({c: {"init": INIT.get(c, []), "Q27": D[c]['Q27'][:3], "M5": m5(c, 5), "primary": D[c]['primary'], "ok": D[c]['ok'], "set": D[c]['set']} for c in D},
          open(R + "/Final Thesis Submission/rework/step4_coverage/shortlists.json", "w"), indent=1)
