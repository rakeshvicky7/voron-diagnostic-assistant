# M3 gap 1 – constructed vs real cases (22 Dec 2026, saved Study 1 answers; no new runs)

Exact top 3, by case group and model:
| Group | Model | M1 none | M2 text | M3 cards | M4 guide | Search only (cards) |
|---|---|---|---|---|---|---|
| Real, first 14 (R01–R14) | Qwen | 4 | 5 | 8 | 3 | 7 |
| | Llama | 4 | 3 | 6 | 2 | |
| | Mistral | 8 | 4 | 6 | 2 | |
| Constructed (28) | Qwen | 11 | 14 | 20 | 11 | 15 |
| | Llama | 15 | 11 | 19 | 9 | |
| | Mistral | 16 | 11 | 16 | 9 | |
| Real, later 16 (R15–R30) | Qwen | 5 | 4 | 5 | 0 | 6 |
| | Llama | 5 | 6 | 8 | 1 | |
| | Mistral | 6 | 4 | 6 | 3 | |

Later real reports (collected after the first Study 1 results, the cleanest test): M1 16 and M3 19 of 48 model–case pairs
(3 models x 16); Qwen 5 vs 5; the search alone 6.

Wording overlap (share of a report's content words that also occur in the confirmed component's card):
constructed 0.29, real 0.18 (mean; one-sided permutation p = 0.009). Real reports in the later batch are longer
(median 21.5 words vs 13–13.5) but share fewer words with the card (0.15).

## Findings
1. The card advantage is concentrated in the constructed cases, whose wording is significantly closer to the cards.
2. On the first 14 real reports the cards helped Qwen (4 -> 8) and Llama (4 -> 6), not Mistral (8 -> 6).
3. On the 16 later real reports there was no clear gain for any model (Qwen 5 -> 5, Llama 5 -> 8, Mistral 6 -> 6).
4. Combined with gap 3: on real reports the language model with cards did no better than the search over the cards alone.

## Suggested thesis text (Section 5.3, "Real and constructed faults", replaces the current paragraph)
The gain from the cards depended on the origin of the case. On the 28 constructed faults, Qwen found 20 with the cards and 11
without documentation; on the 30 real reports, 13 and 9. The constructed reports were written from the same documentation as
the cards and shared more of their wording: on average 29% of a constructed report's content words also occurred in the card of
the confirmed component, against 18% for the real reports (one-sided permutation test, p = 0.009). On the 16 real reports collected
after the first experiments, which are the most independent test, the cards brought no clear gain for any model (Qwen 5 against
5, Llama 8 against 5, Mistral 6 against 6). The H1 result therefore rests largely on the constructed faults and should be
read as an upper estimate for reports written by owners.
