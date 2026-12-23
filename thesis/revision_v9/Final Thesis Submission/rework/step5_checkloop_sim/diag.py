"""Diagnosis of held-out misses in the ideal run (reliable answers, no error). Descriptive only; no design change."""
import sys, json, random, collections; sys.path.insert(0, '.')
import step5 as S
E = S.E
cat = collections.Counter(); ex = collections.defaultdict(list); pairs = collections.Counter()
for c in S.held:
    truth = S.ALL[c]['primary']; cands = S.shortlist(c)
    x = S.run_case(c, 3, "mix", "det", 0.0, random.Random(0), verify=False)
    if x['first']: continue
    if truth not in cands: cat['1 right part not on shortlist'] += 1; ex['1'].append(c); continue
    # rerun to get final leader
    pm, ev, pmfull = S.prior(c, cands, "mix"); asked = []
    for _ in range(3):
        sid = S.choose(pm, ev, asked)
        if sid is None: break
        asked.append(sid); pm = S.update(pm, sid, S.pyes_true(pmfull, truth, sid) >= 0.5)
    lead = S.part_dist(pm)[0]
    if lead in S.ALL[c]['ok']: cat['2 leader is an accepted alternative'] += 1; ex['2'].append(c); continue
    # would the leader answer all the asked checks the same way as the truth?
    same = all((S.pyes_true(pmfull, truth, s) >= 0.5) == (S.pyes_true(pmfull, lead, s) >= 0.5) for s in asked)
    if len(asked) < 3: cat['3 ran out of useful checks (<3 asked)'] += 1; ex['3'].append(c)
    elif same: cat['4 checks asked could not separate truth from leader'] += 1; ex['4'].append(c)
    else: cat['5 checks separated them, but prior/update still favoured leader'] += 1; ex['5'].append(c)
    pairs[(truth, lead)] += 1
for k in sorted(cat): print(k, cat[k], ex[k[0]][:12])
print("most common truth -> leader confusions:", pairs.most_common(8))
