# Arm R, 101 held-out cases, Qwen3.5 27B (thesis method unchanged, thinking off), 1 Dec 2026
Copied from the printed output; per-case files pending (R_held_qwen35_results.zip).

| Method | Right first | Within 2 checks | Top 3 |
|---|---|---|---|
| Symptom graph alone | 54/101 | 71/101 | 75/101 |
| R, Qwen 2.5 32B (thesis) | 56/101 | 77/101 | 87/101 |
| R, Qwen3.5 27B | 61/101 | 80/101 | 88/101 |
| graph + R, Qwen 2.5 32B (thesis) | 63/101 | 78/101 | 85/101 |
| graph + R, Qwen3.5 27B | 64/101 | 76/101 | 84/101 |

Qwen3.5 answered 100/101 (H71: invalid JSON). Self-critique revised 67 rankings; judged the message 'enough' in 34 cases
(Qwen 2.5: 0). Time 337 min.
