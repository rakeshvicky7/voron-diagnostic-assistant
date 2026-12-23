# Arm R fixes, 43 development cases, Qwen3.5 27B (thinking off), 1 Dec 2026 (copied from the printed output)

| Variant | R right first | R within 2 | R top 3 | graph+R right first | graph+R top 3 |
|---|---|---|---|---|---|
| Baseline (self-critique) | 29 | 34 | 37 | 30 | 41 |
| Graph check instead of self-critique | 28 | 37 | 40 | 31 | 41 |
| Facts with quotes | 20 | 34 | 37 | 29 | 39 |
| Facts with quotes + graph check | 24 | 33 | 38 | 28 | 40 |

Reading
- Graph check: same right first (28 vs 29), slightly better shortlist (top 3 40 vs 37). Small, not significant on 43 cases.
- Facts with quotes: clearly worse (29 -> 20). Likely cause: the quote check drops facts the model paraphrased, so the
  reasoning gets less information (it judged the message 'enough' in 1 case instead of 6). Rejected.
- With the stronger model, the internal fixes no longer add much: the remaining errors are mostly missing information.
