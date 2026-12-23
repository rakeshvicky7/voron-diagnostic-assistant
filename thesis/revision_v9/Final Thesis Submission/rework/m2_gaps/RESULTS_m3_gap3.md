# M3 gap 3 – retrieval alone vs the language model with cards (hybrid search, run by RR on 22 Dec 2026)

Files: retrieval_only_hybrid.md/.csv, retrieval_gold_hybrid.md/.csv (script m3_retrieval_only.py, same hybrid search as the study).

## Retrieval alone (cards ranked by the search, no language model) vs M3
| Ranking | Top 3 (58) | First (58) | Real top 3 (30) | Constructed top 3 (28) |
|---|---|---|---|---|
| Retrieval only, full cards | 28 | 16 | 13 | 15 |
| Retrieval only, cards without failure modes | 28 | 13 | 11 | 17 |
| M1 no documentation | 20 | 13 | 9 | 11 |
| M3 cards + Qwen2.5 7B | 33 | 19 | 13 | 20 |

Paired (exact top 3), M3 vs retrieval only: all 8 vs 3 (p = 0.23); real 2 vs 2 (p = 1.0); constructed 6 vs 1 (p = 0.13).
First rank: 5 vs 2 (p = 0.45). Retrieval only vs M1: 14 vs 6 (p = 0.12).

## Coverage of the search
Confirmed card among the 5 retrieved: 38 of 58. Retrieved: M3 found 32 of 38 (84%), M1 18. Not retrieved: M3 found 1 of 20.

## M2 gold-document check, now with the full hybrid search
Gold document retrieved: 26 of 58 (full link 7 of 12; partial 15 of 31). Link documented and retrieved: 22 cases, M1 11, M2 14;
documented but not retrieved: 21 cases, M1 8, M2 7; no link: 15 cases, M1 1, M2 2. Same conclusion as the keyword-only check.
M2 used a retrieved relevant document in 14 of 22 cases (64%); M3 used a retrieved relevant card in 32 of 38 (84%).

## Findings
1. Most of the card benefit comes from the search: ranking the cards alone reaches 28 of 58, M3 33 (difference not significant).
2. On the 30 real reports, the language model with cards (13) did no better than the search alone (13). Its extra gains came from constructed cases (6 vs 1), whose wording comes from the same documents as the cards.
3. The search sets the ceiling: if the confirmed card was not among the five retrieved, M3 found it once in 20 cases.
4. When the relevant knowledge was retrieved, the structured card was used more often (84%) than the retrieved document passage (64%).
5. Failure modes did not change retrieval-only top 3 (28 with and without), but improved the first rank (16 vs 13).

## Suggested thesis text (Section 5.3, after the M3 result)
A post hoc control ranked the 28 cards by the same hybrid search, without the language model, and took the three highest as the answer. This search alone placed the confirmed component among the first three in 28 of 58 faults, compared with 33 for M3 and 20 for M1 (M3 against search alone: 8 against 3, p = 0.23). On the 30 real reports, the language model added nothing to the search (13 each); its additional successes came from constructed faults, whose wording derives from the same documentation as the cards. The search also limited what the model could find: when the confirmed card was not among the five retrieved, M3 found the component in one of 20 cases, compared with 32 of 38 when it was. Most of the benefit of the cards therefore lies in making the right component retrievable from the owner's words; when the relevant knowledge was retrieved, the model used a card more often (84%) than a document passage (64%).
