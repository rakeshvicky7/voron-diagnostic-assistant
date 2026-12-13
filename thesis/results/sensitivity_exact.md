# Sensitivity of the symptom graph to its probability estimates (exact scoring)

EXACT scoring (primary part only; added 13 Dec 2026 for the reviewers). Symptom graph only (word reading, no language model). Exact first / exact top 3 in %. Noise rows: mean and range over 50 runs.

| Variant | development (43): right first | development (43): top 3 | held-out (101): right first | held-out (101): top 3 |
|---|---|---|---|---|
| Original estimates (thesis) | 47 | 81 | 28 | 56 |
| Random noise +/-30 % on every number | 46 (37-60) | 80 (70-86) | 27 (24-34) | 53 (50-56) |
| Random noise +/-50 % on every number | 44 (35-60) | 79 (72-86) | 28 (24-34) | 52 (48-56) |
| Two levels only (0.7 / 0.3) | 44 | 84 | 32 | 57 |
| Equal priors | 42 | 81 | 27 | 51 |
| Structure only (all P = 0.7, equal priors) | 40 | 84 | 29 | 51 |
