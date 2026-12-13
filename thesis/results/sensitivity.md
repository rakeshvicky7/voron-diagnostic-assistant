# Sensitivity of the symptom graph to its probability estimates

Symptom graph only (word reading, no language model). Right first / top 3 in %. Noise rows: mean and range over 50 runs.

| Variant | development (43): right first | development (43): top 3 | held-out (101): right first | held-out (101): top 3 |
|---|---|---|---|---|
| Original estimates (thesis) | 65 | 91 | 53 | 73 |
| Random noise +/-30 % on every number | 62 (56-67) | 89 (81-95) | 52 (49-56) | 72 (69-75) |
| Random noise +/-50 % on every number | 60 (49-70) | 88 (81-95) | 52 (46-56) | 72 (67-76) |
| Two levels only (0.7 / 0.3) | 63 | 93 | 56 | 74 |
| Equal priors | 58 | 91 | 50 | 70 |
| Structure only (all P = 0.7, equal priors) | 58 | 91 | 50 | 70 |

Reading: on the held-out cases, random noise of +/-30 % or +/-50 % on all 415 numbers changes the first guess by about
1 point on average (worst run -7 points); reducing every probability to two levels even scores slightly higher (56 %);
keeping only the structure (which symptom belongs to which failure mode, all numbers equal) still reaches 50 % / 70 %,
3-4 points below the estimates. The development cases drop a little more (62-58 %), as expected, because the numbers were
refined on them. Conclusion: the diagnostic power comes mainly from the STRUCTURE of the knowledge (which failure modes
cause which symptoms), not from the exact probability estimates; the estimates add only a few points.
