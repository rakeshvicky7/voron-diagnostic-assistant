# One-check test: is the result of one targeted check enough? (written 7 Dec 2026, before any run)

## Question
With the first report and the later thread facts (run H1, Nemotron 3 Ultra), 43 of 86 held-out cases were still wrong on
the exact part. Is the missing piece the result of one targeted check (a measurement, an inspection, a configuration line
or the G-code), and can the model use such a result to localise the part?

## Material (eval/check_test/checks.json, fixed before the run)
For each of the 43 cases, the AI assistant (Claude) wrote one check that separates the model's H1 first choice from the
labelled part, and its result as it would read on the confirmed fault, from the report, the thread facts, the labelled part
and the confirmed cause. Rules: an observation, measurement or file content a technician could obtain at the machine; it
does not name a part as faulty and does not state the fix or the outcome of replacing a part. Types: mechanical 16,
electrical 12, configuration 8, thermal 3, software (G-code) 3, observation 1.

## Run
H2 = H1 (normal knowledge pack, single call, same prompt and settings) with "Result of one further check made at the
machine: - <check>" appended. Model: Nemotron 3 Ultra (NVIDIA free endpoint), as H1. Cases: the 43 H1 misses.

## Measures
Exact part first (primary), accepted first, exact top 3; by check type; number of cases where the model keeps its H1 answer
despite the check; the cases still wrong are listed. H1 is wrong first on all 43 cases by construction, so the count of
cases solved is the effect; McNemar is reported only for completeness.

## Expectations stated in advance
Most cases become right first with one check; configuration and electrical checks are used reliably; some mechanical
observations are not.

## Limits (to be stated with the result)
Upper bound: the checks were written knowing the answer, so the test shows whether the model can use the deciding
evidence, not whether a technician or the model would choose that check. Written by the same AI assistant that prepared
the labels. No control with a misleading check, so following the check cannot be separated from obeying any check.
One model, 43 cases.

## Amendment (7 Dec 2026, after the H2 result, before the control run): misleading-check control H3
- Same 43 cases, same prompt as H2, but the appended check result points to a wrong part (misleading_checks.json, written by
  Claude before the run): the target is never the labelled part, an accepted alternative, or the model's H1 first answer;
  same check type and similar length; most also state a normal result for the part the true check implicated.
- Measures: misleading target ranked first; target in top 3; model keeps its H1 answer; exact and accepted first; and how
  many of the cases solved by the true check also follow the misleading check.
- Reading fixed in advance: a check result that points to a part should move a diagnostic model, so following a misleading
  check is not by itself an error. If the model follows the misleading check about as often as it followed the true one,
  the H2 gain shows that the model adopts a single check result readily, and the value of a check depends on choosing the
  right one; if it follows it much less often, the model weighs the check against the report and the facts. Some
  misleading results sit uneasily with the thread facts; resisting those counts as weighing the evidence.
