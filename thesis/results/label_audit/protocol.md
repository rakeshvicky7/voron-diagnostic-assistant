# Blind human label audit – protocol (written before any judging, 13 Dec 2026)

**Question.** Are the reference labels of the held-out cases right, and are they as reliable for the cases the reference configuration missed as for the cases it got right?

**Reviewer.** The same mechanical engineer who reviewed the 13 final-batch cases (not involved in the project). He judges alone and is not told which cases were missed.

**Sample (fixed before judging).**
- Pool: the 71 newly collected real held-out cases (test_C to test_H), minus the 13 cases the engineer already reviewed = 58 cases.
- Split by the reference configuration (three-step Qwen3.5 27B with the pack, held-out run): 41 misses (exact first rank wrong), 17 hits.
- Random sample with seed 20261213: 15 misses and 15 hits = 30 cases, shown in random order.
- Key: `sample_key_do_not_send.csv` (never sent to the reviewer).

**Procedure.**
1. Step 1 (blind): the reviewer reads each thread and records the confirmed cause, the faulty part (from the 31-part list or "unclear"), other acceptable parts, a confirming quote and how sure the thread is. No labels or model output are shown.
2. Step 2 (after Step 1 is returned): the reviewer sees the author's primary part, accepted alternatives and recorded cause, and gives a verdict: agree / agree with primary but not all alternatives / disagree / cannot judge.
3. Step 1 answers are not changed after Step 2.

**Endpoints (fixed in advance).**
- Primary: share of cases where the reviewer's blind faulty part (Step 1) equals the author's primary label; reported with a 95% Wilson interval, overall and for misses and hits separately.
- Secondary:
  - blind part inside the author's accepted set (primary or alternative);
  - Cohen's kappa between the blind part and the primary label (over the parts used);
  - Step 2 verdicts (agree / partial / disagree / cannot judge);
  - difference in primary agreement between misses and hits, two-sided Fisher exact test.
- Cases the reviewer marks "unclear" / "cannot judge" are reported and excluded from the agreement rates.

**Use in the thesis.** Results are reported as they are (Sections 3.4.2 and 9.4). If a label is judged wrong, the case is NOT relabelled in the main results; instead a sensitivity analysis re-scores the held-out results without the disputed cases. Interpretation fixed in advance: a clearly lower agreement for misses than for hits would mean that part of the "missed" cases reflect label error, weakening the ranking-failure interpretation of Chapter 7.
