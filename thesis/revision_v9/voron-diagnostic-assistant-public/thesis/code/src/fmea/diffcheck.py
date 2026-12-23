"""Discriminating check (experiment): instead of the fixed check text of the leading failure mode, propose the one
check whose answer best separates the two leading suspect parts.

A check is one of the observable symptom questions (look, listen, feel, screen, test, measure; not 'context'). For the
top two parts, the expected answer under each part is P(yes | part) = sum over its failure modes of
P(mode | report) x P(symptom | mode). The check with the largest information gain about WHICH OF THE TWO parts is at
fault, per unit of effort (engine.COST), is chosen. The ranking itself is not changed.
"""
try:
    from . import engine as E
except ImportError:
    import engine as E

MIN_GAIN = 0.05

def _part_yes(pm3, sid):
    out = {}
    for part, modes in pm3.items():
        z = sum(modes.values()) or 1.0
        out[part] = sum(p * E.p_sym(m, sid) for m, p in modes.items()) / z
    return out

def fixed_check(text):
    """What the assistant shows today: the stored check of the most likely failure mode of the first part."""
    ev = E.link(text); pm, pp = E.posterior(ev, named=E.mentions(text))
    first = next(iter(pp))
    best = max((m for m in pm if E.MODES[m]["part"] == first), key=lambda m: pm[m])
    return {"part": first, "mode": E.MODES[best]["name"], "check": E.MODES[best]["check"]}

def differential_check(text, k=2):
    ev = E.link(text); pm, pp = E.posterior(ev, named=E.mentions(text))
    parts = list(pp)[:k]
    pm3 = {p: {m: v for m, v in pm.items() if E.MODES[m]["part"] == p} for p in parts}
    sub = {m: v for p in parts for m, v in pm3[p].items()}; z = sum(sub.values()) or 1.0; sub = {m: v / z for m, v in sub.items()}
    cands = []
    for sid, (q, how, _) in E.S.items():
        if how == "context" or sid in ev: continue
        g = E.question_gain(sid, sub)
        if g >= MIN_GAIN: cands.append((g / E.COST.get(how, 1.0), g, sid))
    if not cands:
        f = fixed_check(text); f.update({"kind": "fixed (no separating check found)", "parts": parts}); return f
    cands.sort(reverse=True); _, g, sid = cands[0]
    yes = _part_yes(pm3, sid)
    hi = max(yes, key=yes.get); lo = min(yes, key=yes.get)
    q = E.S[sid][0]
    text_out = (f"{q} If yes, this points to the {E._name(hi) if hasattr(E, '_name') else hi.replace('_', ' ')}; "
                f"if no, rather to the {E._name(lo) if hasattr(E, '_name') else lo.replace('_', ' ')}.")
    return {"kind": "differential", "parts": parts, "symptom": sid, "gain_bits": round(g, 3),
            "p_yes": {p: round(v, 2) for p, v in yes.items()}, "check": text_out}
