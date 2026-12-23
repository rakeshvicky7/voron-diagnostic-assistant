# Arm R: the model reasons with the whole printer knowledge (held, 101 cases)

Model: qwen2.5:32b-instruct; knowledge pack in every call (about 14,000 tokens). The model answered 101/101 cases. Self-critique revised the ranking in 98 cases; it judged the message 'enough' in 0 cases. Total time 151 min.

| Method | Right first | Within 2 checks | Top 3 |
|---|---|---|---|
| Symptom graph alone (thesis) | 54/101 (53 %) | 71/101 (70 %) | 75/101 (74 %) |
| Arm R: model reasoning with full knowledge | 56/101 (55 %) | 77/101 (76 %) | 87/101 (86 %) |
| Symptom graph + R boost | 63/101 (62 %) | 78/101 (77 %) | 85/101 (84 %) |
| Symptom graph + arm G boost | 61/101 (60 %) | 77/101 (76 %) | 86/101 (85 %) |

## Analysis (exact McNemar, same 101 cases)
- Arm R alone vs symptom graph: right first 25 vs 23 cases (p = 0.89, no difference); top 3: 21 vs 9 (p = 0.043, R better).
- Symptom graph + R boost vs symptom graph: right first 13 vs 4 (p = 0.049); top 3 13 vs 3 (p = 0.021).
- Graph + R vs graph + arm G: right first 9 vs 7 (p = 0.80), top 3 2 vs 3: no difference.
- By kind: log-visible faults (56) R 32 first vs graph 26; mechanical/material (45) R 24 vs graph 28. Configuration faults (17): R 9 vs graph 7.
- Prompts were fixed on the development cases before this run. Qwen 2.5 32B on a Kaggle GPU (2x T4), 151 min.
