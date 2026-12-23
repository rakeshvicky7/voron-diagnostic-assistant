# Arm R on the 43 development cases: Qwen3.5 27B vs Qwen 2.5 32B (same method, same prompts, thinking off)

| | Qwen 2.5 32B | Qwen3.5 27B |
|---|---|---|
| R right first | 21/43 (49 %) | 29/43 (67 %) |
| R right first, without self-critique | 26/43 | 25/43 |
| R top 3 | 38/43 | 37/43 |
| graph + R right first | 31/43 | 30/43 |
| graph + R top 3 | 39/43 | 41/43 |
| Self-critique: fixed / broke | 5 / 10 | 6 / 2 |
| Judged the message 'enough' | 0 | 6 |
| Time | 146 min | 133 min |

Qwen 2.5 -> Qwen3.5, R right first: 12 gained, 4 lost (exact McNemar p = 0.077). graph + R: 2 gained, 3 lost (p = 1).
By subset (R right first): practice 11 -> 11; test_A 10 -> 18.

Reading
- The newer model gains almost entirely in the self-critique step: without it both models score about the same (26 vs 25).
  Qwen 2.5's critique broke more than it fixed; Qwen3.5's critique fixes more than it breaks. So the critique problem is
  mainly a weak-model problem, not a flaw of the step itself.
- R with Qwen3.5 (29/43) now matches graph + R (30-31/43) on its own; combining with the graph no longer adds on right first,
  but raises top 3 to 41/43.
- Qwen3.5 sometimes says the message is enough (6 cases), which matters for the questioning loop's stop rule.
- 43 cases only; development cases (the graph was tuned on them).
