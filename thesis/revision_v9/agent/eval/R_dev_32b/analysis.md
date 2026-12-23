# Arm R baseline on the 43 development cases (Qwen 2.5 32B, Kaggle, 30 Nov 2026)

| Method | Right first | Top 3 |
|---|---|---|
| Symptom graph alone | 28/43 (65 %) | 39/43 |
| R (pack), thesis version | 21/43 (49 %) | 38/43 |
| R (pack), without self-critique | 26/43 (60 %) | 37/43 |
| graph + R (pack) | 31/43 (72 %) | 39/43 |
| graph + R (pack), without self-critique | 30/43 (70 %) | 39/43 |
| R (no pack) | 18/43 (42 %) | 33/43 |
| R (no pack), without self-critique | 19/43 (44 %) | 34/43 |

"Without self-critique" was computed from the saved answers of steps 1-2 (no new model calls).

Funnel (pack): right part among candidates 37/43; first after the check 26/43; first after the critique 21/43.
Self-critique (pack): fixed 5, broke 10 (removing it: +10 / -5, exact McNemar p = 0.30).
By subset: practice (15) critique helps (R 11 vs 8 without); test_A (28) critique hurts (10 vs 18 without).

Reading
- Same pattern as held-out: R finds the right part (86 %) but loses it in ranking; the self-critique is the largest single loss.
- graph + R is the best combination on development too (31/43); it is robust to the critique (31 vs 30).
- The symptom graph looks strong here (28/43) because it was built and tuned on these cases; on held-out it is 54/101.
- The knowledge pack helps R (21 vs 18; 26 vs 19 without critique).
- Next: R_CRITIQUE=graph (feedback from the failure table instead of self-judgement) and R_FACTS=1, run on these 43 cases
  reusing the saved step 1-2 answers (eval/orchestrator_cache.json is now in kaggle_R_dev_upload.zip).
