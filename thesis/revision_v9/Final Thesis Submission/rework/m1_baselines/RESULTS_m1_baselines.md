# M1 against chance and frequency baselines (Study 1, 58 cases, exact top 3) – 22 Dec 2026

Script: `m1_baselines.py` (saved Study 1 outputs, labels from evaluation/ground_truth.csv). No new model runs.

| Configuration | Exact top 3 | 95% CI (%) | p vs chance (one-sided binomial) | Exact first | Mean candidates given |
|---|---|---|---|---|---|
| Chance (3 random of 28 parts) | 6.2 expected | – | – | 2.1 expected | 3 |
| Frequency, 3 most common parts (leave-one-out, fair) | 7 | – | – | – | 3 |
| Frequency, 3 most common parts chosen with all labels known (optimistic) | 15 | – | – | – | 3 |
| M1 Qwen2.5 7B | 20 | 24–47 | 1.3e-06 | 13 | 2.55 |
| M1 Llama 3.1 8B | 24 | 30–54 | 1.7e-09 | 13 | 2.91 |
| M1 Mistral 7B | 30 | 39–64 | 1.1e-14 | 12 | 2.97 |
| M3 cards, Qwen2.5 7B (reference) | 33 | 44–69 | 1.1e-17 | 19 | 2.47 |

M1 Qwen2.5 7B by case type: real 9/30 (chance 3.2), constructed 11/28 (chance 3.0).

## Findings
1. All three models without documentation were far above chance (about 6) and above the fair frequency baseline (7); Qwen (20) also beat the optimistic frequency baseline (15). M1's knowledge is therefore real, not guessing.
2. The models gave different numbers of candidates: Qwen gave fewer than three in 17 of 58 cases (mean 2.55), Llama and Mistral almost always three. A top-3 measure rewards longer lists, so part of the difference between models (e.g. Mistral 30) reflects list length, not knowledge. Exact-first scores are similar across models (12–13).
3. The cards reached 33 with even shorter lists (mean 2.47), so the card advantage over M1 Qwen is not an artefact of list length.

## Suggested sentence for the thesis (Section 5.3)
Without documentation, Qwen2.5 7B placed the confirmed component among its first three in 20 of 58 faults, compared with about six expected by chance and seven for a baseline that always names the three most frequent components. The models therefore brought diagnostic knowledge from their training, although it was insufficient to localise most faults. Because Qwen often named fewer than three candidates, top-3 counts between models also reflect the length of their lists; their exact first-rank counts were similar (12 to 13 of 58).
