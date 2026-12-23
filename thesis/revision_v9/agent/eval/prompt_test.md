# Prompt experiment: arm G (graph RAG) with three prompts

Same model (qwen2.5:7b-instruct), temperature 0, seed 42, same tools, evidence and budget. Only the system prompt changes.
'Graph + G' = the final assistant: the symptom graph boosted by arm G's top 3 (weights 5/3/2), scored like src/fmea/evaluate.py.

## development (test_A, 28)

| Prompt | Cases run | G: right first | G: top 3 | Graph + G: right first | Graph + G: top 3 | No valid answer | Mean time (s) |
|---|---|---|---|---|---|---|---|
| plain (thesis) | 28 | 11/28 (39%) | 23/28 (82%) | 20/28 (71%) | 24/28 (86%) | 0 | 153 |
| reason | 28 | 9/28 (32%) | 19/28 (68%) | 18/28 (64%) | 23/28 (82%) | 0 | 152 |
| reason + traps | 28 | 9/28 (32%) | 17/28 (61%) | 18/28 (64%) | 25/28 (89%) | 0 | 242 |

Paired test (exact McNemar): new prompt right where plain wrong / the reverse.

| Comparison | Measure | New / plain | p |
|---|---|---|---|
| reason vs plain | G right first | 1 / 3 | 0.625 |
| reason vs plain | G top 3 | 1 / 5 | 0.219 |
| reason vs plain | Graph+G right first | 1 / 3 | 0.625 |
| reason vs plain | Graph+G top 3 | 0 / 1 | 1.000 |
| reason + traps vs plain | G right first | 2 / 4 | 0.688 |
| reason + traps vs plain | G top 3 | 1 / 7 | 0.070 |
| reason + traps vs plain | Graph+G right first | 1 / 3 | 0.625 |
| reason + traps vs plain | Graph+G top 3 | 1 / 0 | 1.000 |

## held-out (test_B, 30)

| Prompt | Cases run | G: right first | G: top 3 | Graph + G: right first | Graph + G: top 3 | No valid answer | Mean time (s) |
|---|---|---|---|---|---|---|---|
| plain (thesis) | 30 | 8/30 (27%) | 27/30 (90%) | 20/30 (67%) | 27/30 (90%) | 0 | 185 |
| reason | 30 | 10/30 (33%) | 26/30 (87%) | 18/30 (60%) | 27/30 (90%) | 0 | 111 |
| reason + traps | 0 (not run yet) | | | | | | |

Paired test (exact McNemar): new prompt right where plain wrong / the reverse.

| Comparison | Measure | New / plain | p |
|---|---|---|---|
| reason vs plain | G right first | 3 / 1 | 0.625 |
| reason vs plain | G top 3 | 1 / 2 | 1.000 |
| reason vs plain | Graph+G right first | 1 / 3 | 0.625 |
| reason vs plain | Graph+G top 3 | 1 / 1 | 1.000 |

