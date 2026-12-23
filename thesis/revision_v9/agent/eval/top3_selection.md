# Selecting the right part from the short list: fusion and agreement (86 real held-out cases, first message)

Post-hoc analysis of saved answers (no new model runs). Rules are standard choices, not tuned on these cases: reciprocal-rank
fusion with k = 60 and equal weights; majority vote of the first choices (ties: symptom graph order). Confirm on a new locked batch.
Methods: symptom graph; Qwen 32B one call (knowledge pack); arm R with pack; arm R without pack.

| Method | Right first | Top 3 |
|---|---|---|
| Symptom graph | 45/86 (52 %) | 62/86 (72 %) |
| Qwen 32B one call | 50/86 (58 %) | 68/86 (79 %) |
| Arm R, with pack | 44/86 (51 %) | 72/86 (84 %) |
| Arm R, no pack | 50/86 (58 %) | 74/86 (86 %) |
| Fusion graph + Qwen | 52/86 (60 %) | 72/86 (84 %) |
| Fusion graph + Qwen + arm R | 51/86 (59 %) | 76/86 (88 %) |
| Fusion of all four | 53/86 (62 %) | 75/86 (87 %) |
| Majority vote of all four | 52/86 (60 %) | 76/86 (88 %) |

## Agreement as a confidence signal

| Methods agreeing on the first part | Cases | That part right |
|---|---|---|
| 4 of 4 | 11 | 9 (82 %) |
| 3 of 4 | 28 | 22 (79 %) |
| 2 of 4 | 39 | 18 (46 %) |
| 1 of 4 (all different) | 8 | 3 (38 %) |

Decision rule: when at least 3 of 4 methods agree (39 of 86 cases), give that part (right in 31, 79 %); otherwise (47 cases)
show the short list and ask the check that separates the top two. In the disagreeing cases, one of the methods' first choices
was right in most cases: the right part is usually on the table, and new evidence (a check) is what separates it.
