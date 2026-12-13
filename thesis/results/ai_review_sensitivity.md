# Independent AI review of the 28 constructed cases + sensitivity analysis (23 Nov 2026)

Reviewer: ChatGPT (GPT-6, thinking), temporary chat, no web search. Step 1 blind (symptom only), step 2 with the intended answers.
Files: evaluation/ai_review_blind.csv, evaluation/ai_review_judgement.csv.

Blind: intended part first 18/28, intended or accepted first 22/28, in top 3 27/28.
Judgement: mean realism 4.4 / 5; cause->symptom correct 22, partly 5, wrong 1 (C25). Verdicts: KEEP 3, KEEP WITH EDIT 23, REMOVE 2 (C22, C25).
Reviewer disagreed with the answer part for 6 configuration faults (C01, C06, C15, C16, C19, C20 -> firmware_config_macros) and for C25 (-> nozzle).

Sensitivity (top 1 / top 3, %; arms A-G strict top 1 = primary part; graph columns as in src/fmea/evaluate.py):
- original: thesis labels
- relabel: firmware_config_macros becomes the primary (and accepted) part for C01, C06, C15, C16, C19, C20
- drop: C22 and C25 removed
- both: relabel + drop

| Labels | n | A | B | C | C2 | D | E | G | graph | graph+G |
|---|---|---|---|---|---|---|---|---|---|---|
| original | 58 | 22/59 | 29/62 | 33/81 | 41/74 | 14/41 | 33/84 | 33/86 | 57/81 | 69/88 |
| relabel | 58 | 17/59 | 24/62 | 31/81 | 40/74 | 10/41 | 29/84 | 29/86 | 57/83 | 69/90 |
| drop | 56 | 23/59 | 30/61 | 34/80 | 43/75 | 14/41 | 34/84 | 34/86 | 57/82 | 70/88 |
| both | 56 | 18/59 | 25/61 | 32/80 | 41/75 | 11/41 | 30/84 | 30/86 | 57/84 | 70/89 |

The order of the arms and every conclusion stay the same. Strict top-1 drops by 2-5 points for the language-model arms under relabelling; top 3 barely moves.
Note: the reviewer's own technical claims (e.g. C25 PTFE/heatbreak) are not verified and may also be wrong.
