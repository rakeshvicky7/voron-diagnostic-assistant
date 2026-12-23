# Arm R, 101 held-out cases: Qwen3.5 27B vs Qwen 2.5 32B (thesis), same method, full pack

| | Qwen 2.5 32B | Qwen3.5 27B | gained / lost | exact McNemar p |
|---|---|---|---|---|
| R right first (primary or accepted) | 56 | 61 | 18 / 13 | 0.47 |
| R right first, strict (primary only) | 34 | 36 | 13 / 11 | 0.84 |
| R top 3 | 87 | 88 | | |
| R top 3, strict | 67 | 69 | | |
| graph + R right first | 63 | 64 | 7 / 6 | 1.0 |
| graph + R right first, strict | 33 | 38 | 9 / 4 | 0.27 |
| graph + R top 3 | 85 | 84 | | |

Symptom graph alone: 54 (strict 28). Qwen3.5 graph + R vs graph alone: 13 gained / 3 lost, p = 0.021. Qwen3.5 R vs graph alone: 24 / 17, p = 0.35.

Funnel (Qwen3.5): right part among candidates 91/100; first after check 59; first after critique 61; top 3 88.
Error types (39 not right first): never considered 7; ranked too low by check 18; moved down by critique 14.
Critique: fixed 16, broke 14. Model listed a correct part as already replaced: 17 cases. Message judged 'enough': 34.

## When is the third call (self-critique) useful? Replay on the saved answers, no new model calls

| Third call used | Model calls | Right first (primary or accepted) | Right first, strict |
|---|---|---|---|
| Never (stop after the check) | 200 | 59 | 41 |
| Always (thesis method) | 300 | 61 | 36 |
| Only when the top two distinct parts tie in the check score | 207 | 57 | 38 |
| Only when they are within one point | 254 | 60 | 36 |

Never vs always: lenient 16 gained / 14 lost by reviewing (p = 0.86); strict 9 / 14 (p = 0.41).
Same pattern as on the 43 development cases (strict 23 -> 22, lenient 25 -> 29): the critique tends to move from the
exact part to an accepted alternative (often an upstream cable, supply or board). The tie rule does not help on held-out.

Reading
- The newer model gives small, non-significant gains on held-out. All arms stay at about 60-64 % right first.
- graph + R remains the only arm significantly better than the graph alone (p = 0.021 with Qwen3.5).
- The candidate list now holds the right part in 91 % of cases; the loss is in choosing between candidates, which most
  often needs an observation the first message does not contain.
- Dropping the third call saves a third of the model calls at no significant cost; which score to prefer (strict or lenient)
  decides the direction.
