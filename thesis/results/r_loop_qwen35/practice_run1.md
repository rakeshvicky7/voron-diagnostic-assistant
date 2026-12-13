# Questioning loop, run 1 (Qwen3.5 27B, 15 practice cases, up to 3 questions, 1 Dec 2026)
Files lost (Kaggle draft session ended); table copied from the printed output.

| After questions | R right first | R top 3 | graph+R right first | graph+R top 3 |
|---|---|---|---|---|
| 0 | 11/15 | 13/15 | 12/15 | 14/15 |
| 1 | 10/15 | 12/15 | 9/15 | 13/15 |
| 2 | 11/15 | 13/15 | 10/15 | 13/15 |
| 3 | 11/15 | 13/15 | 10/15 | 12/15 |

Mean questions asked 2.5 (about 37 in total); "I don't know" answers: 36. Time 143 min.

Reading
- Not a test of the loop: the simulated user could answer almost nothing (36 of about 37 answers were "I don't know"),
  because the practice cases carry only 8 short facts each (problem kind, when, temperature behaviour, recent change).
- graph + R got worse because the graph's word matching also read the technician's questions (e.g. "Is the fan spinning?"
  -> fan symptoms). Fixed after this run: the graph now reads only the owner's opener and informative answers.
- Next: run the loop where the user knows enough, i.e. on real cases with full forum-thread facts (about 15-20 facts each).
