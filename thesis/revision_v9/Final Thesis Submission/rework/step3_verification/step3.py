"""Step 3 (exploratory, offline): a verification rule before changing the diagnosis.
Setting as in step 2 (43 remaining misses, candidates = Nemotron top 3, checks chosen by the failure model without
the label, answers simulated from the confirmed part). Two scenarios: all answers truthful, or the FIRST answer
misleading (flipped). Rules compared:
  R0 no verification: ask one check, follow it.
  R1 verify by repeating: if the answer would change the leading part, repeat the same check (independent reading);
     if the two readings disagree, discard both and ask the next best check.
  R2 verify by an independent check: if the answer would change the leading part, ask the next best different check
     before deciding; decide on all evidence.
  R3 always ask two different checks (no trigger), decide on both.
Counts: right part first at the end, checks used, and (misleading scenario) how often the misleading answer
decided the outcome."""
import json, sys
sys.path.insert(0, "/tmp")
import step2 as S

def ask(pm, ev, asked):
    ch = S.choose(pm, ev, asked)
    return None if not ch else ch[2]

def answer(pmfull, truth, sid, flip):
    y = S.true_pyes(pmfull, truth, sid) >= 0.5
    return (not y) if flip else y

def leader(pm): return next(iter(S.part_dist(pm)))

def run_rule(rule, mislead):
    out = []
    for c in S.CHK:
        truth = S.ALL[c]['primary']; text = S.detailed(c); cands = S.nem_top3(c)
        pm, ev, pmfull = S.prior_modes(text, cands, S.RANKW[:len(cands)])
        asked = []; n = 0; first_flip = mislead
        def get(sid):
            nonlocal n, first_flip
            n += 1; a = answer(pmfull, truth, sid, first_flip); first_flip = False; return a
        lead0 = leader(pm)
        s1 = ask(pm, ev, asked)
        if s1 is None: out.append((c, lead0 == truth, 0)); continue
        asked.append(s1); a1 = get(s1); pm1 = S.update(pm, s1, a1)
        if rule == "R0":
            final = pm1
        elif rule == "R3":
            s2 = ask(pm1, ev, asked)
            final = pm1 if s2 is None else S.update(pm1, s2, get(s2)) if not asked.append(s2) else None
        elif leader(pm1) == lead0:                      # answer did not change the diagnosis: accept it
            final = pm1
        elif rule == "R1":
            a1b = get(s1)                                # repeat the same reading
            if a1b == a1:
                final = S.update(pm1, s1, a1b)
            else:                                        # conflicting readings: drop both, ask next best check
                s2 = ask(pm, ev, asked)
                final = pm if s2 is None else S.update(pm, s2, get(s2)) if not asked.append(s2) else None
        elif rule == "R2":
            s2 = ask(pm1, ev, asked)
            final = pm1 if s2 is None else S.update(pm1, s2, get(s2)) if not asked.append(s2) else None
        out.append((c, leader(final) == truth, n))
    return out

if __name__ == "__main__":
    names = {"R0": "No verification (follow one check)",
             "R1": "Verify by repeating the reading if it changes the diagnosis",
             "R2": "Verify with a second, different check if it changes the diagnosis",
             "R3": "Always ask two different checks"}
    res = {}
    print("| Rule | Truthful answers: right first | checks used (mean) | First answer misleading: right first | checks used (mean) |")
    print("|---|---|---|---|---|")
    for r in ["R0", "R1", "R2", "R3"]:
        t = run_rule(r, False); m = run_rule(r, True); res[r] = {"truthful": t, "misleading": m}
        print(f"| {names[r]} | {sum(x[1] for x in t)}/43 | {sum(x[2] for x in t)/43:.2f} | {sum(x[1] for x in m)}/43 | {sum(x[2] for x in m)/43:.2f} |")
    json.dump(res, open("/tmp/step3_res.json", "w"))
