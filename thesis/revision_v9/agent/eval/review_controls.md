# Control analyses for the examiner review

Scoring: one routine (engine.rank_text) for all graph rankings. 'with alt.' = primary or accepted alternative; 'primary' = primary part only. Right first with 95% Wilson interval.

## A. Ledger summary: symptom graph and language-model variants by subset

| Subset | Method | Right first (with alt.) | Top 3 (with alt.) | Right first (primary) | Top 3 (primary) |
|---|---|---|---|---|---|
| All held-out | graph | 54/101 (53%, 44-63) | 74/101 (73%) | 28/101 (28%, 20-37) | 57/101 (56%) |
| All held-out | graph+G | 61/101 (60%, 51-69) | 86/101 (85%) | 28/101 (28%, 20-37) | 60/101 (59%) |
| All held-out | R_pack | 56/101 (55%, 46-65) | 87/101 (86%) | 34/101 (34%, 25-43) | 67/101 (66%) |
| All held-out | R_nopack | 57/101 (56%, 47-66) | 85/101 (84%) | 32/101 (32%, 23-41) | 62/101 (61%) |
| All held-out | graph+R | 63/101 (62%, 53-71) | 85/101 (84%) | 33/101 (33%, 24-42) | 64/101 (63%) |
| All held-out | oneshot | 50/86 (58%, 48-68) | 68/86 (79%) | 25/86 (29%, 21-39) | 46/86 (53%) |
| Previously exposed (test_B) | graph | 16/30 (53%, 36-70) | 21/30 (70%) | 8/30 (27%, 14-44) | 17/30 (57%) |
| Previously exposed (test_B) | graph+G | 20/30 (67%, 49-81) | 27/30 (90%) | 8/30 (27%, 14-44) | 19/30 (63%) |
| Previously exposed (test_B) | R_pack | 21/30 (70%, 52-83) | 27/30 (90%) | 12/30 (40%, 25-58) | 19/30 (63%) |
| Previously exposed (test_B) | R_nopack | 18/30 (60%, 42-75) | 25/30 (83%) | 10/30 (33%, 19-51) | 18/30 (60%) |
| Previously exposed (test_B) | graph+R | 21/30 (70%, 52-83) | 26/30 (87%) | 12/30 (40%, 25-58) | 20/30 (67%) |
| Previously exposed (test_B) | oneshot | 9/16 (56%, 33-77) | 13/16 (81%) | 3/16 (19%, 7-43) | 8/16 (50%) |
| New Study 2 batches (C-H) | graph | 38/71 (54%, 42-65) | 53/71 (75%) | 20/71 (28%, 19-40) | 40/71 (56%) |
| New Study 2 batches (C-H) | graph+G | 41/71 (58%, 46-69) | 59/71 (83%) | 20/71 (28%, 19-40) | 41/71 (58%) |
| New Study 2 batches (C-H) | R_pack | 35/71 (49%, 38-61) | 60/71 (85%) | 22/71 (31%, 21-42) | 48/71 (68%) |
| New Study 2 batches (C-H) | R_nopack | 39/71 (55%, 43-66) | 60/71 (85%) | 22/71 (31%, 21-42) | 44/71 (62%) |
| New Study 2 batches (C-H) | graph+R | 42/71 (59%, 48-70) | 59/71 (83%) | 21/71 (30%, 20-41) | 44/71 (62%) |
| New Study 2 batches (C-H) | oneshot | 41/70 (59%, 47-69) | 55/70 (79%) | 22/70 (31%, 22-43) | 38/70 (54%) |
| Final locked batch (H) | graph | 13/32 (41%, 26-58) | 20/32 (62%) | 5/32 (16%, 7-32) | 15/32 (47%) |
| Final locked batch (H) | graph+G | 16/32 (50%, 34-66) | 23/32 (72%) | 6/32 (19%, 9-35) | 13/32 (41%) |
| Final locked batch (H) | R_pack | 16/32 (50%, 34-66) | 26/32 (81%) | 10/32 (31%, 18-49) | 20/32 (62%) |
| Final locked batch (H) | R_nopack | 18/32 (56%, 39-72) | 25/32 (78%) | 9/32 (28%, 16-45) | 17/32 (53%) |
| Final locked batch (H) | graph+R | 15/32 (47%, 31-64) | 25/32 (78%) | 6/32 (19%, 9-35) | 17/32 (53%) |
| Final locked batch (H) | oneshot | 15/32 (47%, 31-64) | 24/32 (75%) | 9/32 (28%, 16-45) | 17/32 (53%) |
| Real faults only | graph | 46/87 (53%, 42-63) | 63/87 (72%) | 22/87 (25%, 17-35) | 47/87 (54%) |
| Real faults only | graph+G | 50/87 (57%, 47-67) | 73/87 (84%) | 22/87 (25%, 17-35) | 50/87 (57%) |
| Real faults only | R_pack | 44/87 (51%, 40-61) | 73/87 (84%) | 26/87 (30%, 21-40) | 55/87 (63%) |
| Real faults only | R_nopack | 50/87 (57%, 47-67) | 74/87 (85%) | 28/87 (32%, 23-43) | 54/87 (62%) |
| Real faults only | graph+R | 51/87 (59%, 48-68) | 72/87 (83%) | 26/87 (30%, 21-40) | 52/87 (60%) |
| Real faults only | oneshot | 50/86 (58%, 48-68) | 68/86 (79%) | 25/86 (29%, 21-39) | 46/86 (53%) |
| Real with thread facts (86) | graph | 45/86 (52%, 42-63) | 62/86 (72%) | 22/86 (26%, 18-36) | 47/86 (55%) |
| Real with thread facts (86) | graph+G | 49/86 (57%, 46-67) | 72/86 (84%) | 22/86 (26%, 18-36) | 50/86 (58%) |
| Real with thread facts (86) | R_pack | 44/86 (51%, 41-61) | 72/86 (84%) | 26/86 (30%, 22-41) | 55/86 (64%) |
| Real with thread facts (86) | R_nopack | 50/86 (58%, 48-68) | 74/86 (86%) | 28/86 (33%, 24-43) | 54/86 (63%) |
| Real with thread facts (86) | graph+R | 50/86 (58%, 48-68) | 71/86 (83%) | 26/86 (30%, 22-41) | 52/86 (60%) |
| Real with thread facts (86) | oneshot | 50/86 (58%, 48-68) | 68/86 (79%) | 25/86 (29%, 21-39) | 46/86 (53%) |

## B. Simple baselines on the same extracted symptoms (101 held-out)

| Method | Right first | Top 3 |
|---|---|---|
| Prior only (most common failure parts) | 28/101 (28%, 20-37) | 49/101 (49%) |
| Symptom overlap count (no probabilities) | 44/101 (44%, 34-53) | 76/101 (75%) |
| Symptom graph (Bayes) | 54/101 (53%, 44-63) | 74/101 (73%) |

## C. Question selection under the internal oracle (3 questions, answers generated from the graph's own links; 101 held-out)

| Question choice | Right first | Top 3 |
|---|---|---|
| Information gain per effort (graph) | 66/101 (65%, 56-74) | 84/101 (83%) |
| Fixed order (most common symptom first) | 57/101 (56%, 47-66) | 83/101 (82%) |
| Random among candidate questions (mean of 5 seeds) | 60.0/101 (60%) | 79.2/101 (79%) |

## D. Candidate recall vs ranking (86 real held-out cases with every method, with alt.)

| Method | Top 3 contains the part (recall) | Right first | Right first given in top 3 (ranking) |
|---|---|---|---|
| graph | 62/86 (72%) | 45/86 (52%) | 45/62 (73%) |
| oneshot | 68/86 (79%) | 50/86 (58%) | 50/68 (74%) |
| R_pack | 72/86 (84%) | 44/86 (51%) | 44/72 (61%) |
| R_nopack | 74/86 (86%) | 50/86 (58%) | 50/74 (68%) |

One call vs three-step arm R (both with the knowledge pack), same 86 cases: arm R right first where one call was not: 12; the reverse: 18.

## E. Agreement as a confidence signal (86 cases)

| Rule | Coverage (cases answered) | Right among answered (95% CI) | Right among the rest |
|---|---|---|---|
| 3 or 4 of 4 agree (graph + three Qwen 32B variants) | 39/86 (45%) | 31/39 (79%, 64-89) | 21/47 (45%) |
| Graph and Qwen one call agree (two model families) | 36/86 (42%) | 27/36 (75%, 59-86) | 18/50 (36%) |
