# Counterfactual experiment – findings (analysed 7 Dec 2026; runs F1–F6 on Kaggle, Qwen3.5 27B / 9B)

Sources: results.md (tools/counterfactual_analyse.py), extra_analysis.txt (/tmp/cfx.py copied below), kaggle_logs/.

## Condition A – unknown machine (names removed, identifiers replaced)
- 27B single call: exact first 61 (normal) vs 64 (anonymised) of 144; accepted 90 vs 92; McNemar p = 0.71 / 0.85.
- Same first part in 100 of 144 cases; unaffected exact 49 vs 49.
- Reading: no drop. On this test, accuracy does not depend on recognising the Voron by name or on the familiar
  identifiers (combined intervention; it does not prove the absence of training exposure).
- Protocol expectation ("small drop") not met in direction: no drop.

## Condition B – modified machine (21 affected cases: 9 development, 12 held-out)
| Run | Documented cause first | in top 3 | Usual (ruled-out) cause first | Other |
|---|---|---|---|---|
| F1 27B normal (baseline) | 1 | 7 | 12 | 8 |
| F3 27B modified, single call | 13 | 18 | 4 | 4 |
| F4 27B modified, three steps | 10 | 18 | 2 | 9 |
| F5 9B normal (baseline) | 1 | 6 | 11 | 9 |
| F6 9B modified, single call | 13 | 16 | 2 | 6 |
- Switches to the documented cause vs baseline: F3 12/0 (p < 0.001), F4 9/0 (p = 0.004), F6 12/0 (p < 0.001).
- By split (documented cause first): F3 dev 5/9, held-out 8/12; F4 4/9, 6/12; F6 4/9, 9/12.
- By modification: thermistor potted (1) 4/4 in F3; heater/PSU (2) 3/4; Z probe (3) 1/2; bed relay (4) 2/2;
  extruder via umbilical (5) 1/3; door PAUSE macro (6) 2/2; hotend fan on DC loom (7) 0/4 (F3), 2/4 (F4).
- Persistent habit / other: under-extrusion and reversed feed stay "extruder motor"/slicer (mod 5); heat-creep reports
  stay "hotend fan"/heatbreak/slicer (mod 7) – the symptom wording strongly cues the usual part.

## Side effects on the 123 unaffected cases
- Exact accuracy unchanged: 27B 49 -> 48 (lost 9, gained 8, p = 1.0); 9B 36 -> 43 (p = 0.12).
- Over-application: in 17 (F3), 22 (F4) and 12 (F6) unaffected cases the first failure mode is one of the new modified
  modes (mostly "PSU sags under heater load" and "toolhead-cable temperature signal"); only 4, 4 and 2 of these are the
  labelled part, i.e. the model extends a documented statement beyond its scope.
- Three steps (F4) change many unaffected first answers (same as the normal three-step run in 46 of 89 held-out
  unaffected cases).

## Against the expectations written in the protocol
- "Follows the documentation in most affected cases": partly met – 13 of 21 first, 18 of 21 in the top 3 (27B).
- "Three steps follow it at least as often": not met – 10 vs 13.
- "9B falls back to the usual cause more often": not met – 9B 13/21 documented, 2/21 usual cause.

## Reading for RQ2 (bounded to the tested printer, cases and configurations)
- The models use the supplied documentation: an explicit, coherent statement in the documentation moves the first answer
  away from the usual cause in most affected cases, for both sizes, consistent with Xie et al. (2024).
- Where the symptom wording strongly cues a usual cause, and the usual failure mode is still listed (marked as not
  occurring), the usual answer persists in some cases – consistent with confirmation bias when supporting and
  contradicting evidence are both present.
- The models also over-apply documented statements to cases they do not concern, which shows sensitivity to the supplied
  text without scope checking.
- Following explicit documentation did not depend on model size (9B = 27B) and was not improved by the three-step
  reasoning procedure.
