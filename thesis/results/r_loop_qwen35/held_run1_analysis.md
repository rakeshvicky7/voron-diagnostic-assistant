# Questioning loop on real held-out cases (Qwen3.5 27B, thread-fact user), 32 cases finished (run stopped early; dialogues file)

| Questions asked | R first | R top 3 | R strict first | graph+R first | graph+R top 3 | graph+R strict |
|---|---|---|---|---|---|---|
| 0 | 18 | 28 | 13 | 21 | 27 | 11 |
| 1 | 19 | 29 | 12 | 19 | 28 | 8 |
| 2 | 17 | 28 | 9 | 21 | 28 | 11 |
| 3 | 19 | 30 | 11 | 21 | 28 | 11 |

0 -> 3 questions: R first +4/-3 (p = 1.0); strict +1/-3; graph+R first unchanged. No effect.

Why
- The simulated user could answer 6 of 72 questions; 66 were "I don't know". R asks for new tests or fine distinctions
  (pluck the A/B belts, does the PSU trip at once or after seconds) that the forum poster never reported, so the thread
  facts cannot answer them. A real owner could often do the test; an offline simulation cannot produce the result.
- 24 of 72 questions repeated the previous question almost word for word after an "I don't know": the loop gives R no
  memory of what was already asked.

Run-to-run variation (important for all comparisons)
- Turn 0 is the same R call on the same message as the 101-case held-out run (same model version, temperature 0, seed 42),
  but in a different Kaggle session. On these 32 cases: first part identical in 19/32; right first 22 (held run) vs 18 (loop).
- So single-run differences of a few cases (e.g. Qwen 2.5 56 vs Qwen3.5 61 on 101) are within run-to-run variation.

Next
1. Loop fix: tell R which questions were already asked and unanswered; ask for something the owner can see, hear or read.
2. Answers to test questions need a source that can produce results: the virtual printer (twin agent) - the simulation idea.
3. Report run-to-run variation; claims need repeated runs.
