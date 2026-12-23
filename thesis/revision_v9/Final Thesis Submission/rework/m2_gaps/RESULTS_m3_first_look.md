# M3 (component cards) – first look (22 Dec 2026)

Cards: 28 (one per Study 1 component), median 712 characters (285–1,915). Content: function, 62 correct values and 15 pins
(script, from the firmware configuration), 60 links (AI-assisted, from the manual), 52 class-level failure modes (part-class
templates), source per fact. Search: same hybrid search as M2 over the 28 cards, top 5 within 6,000 characters (about five whole cards).

Run behaviour (saved logs): mandatory first search in all 58 cases; extra searches in 1 case; ask_technician never used.

## Is the confirmed component's card retrieved? (BM25 half of the search, reproduced offline)
| First search | Cases | M1 top 3 | M3 top 3 |
|---|---|---|---|
| Confirmed card among the 5 | 33 | 15 | 27 |
| Not among them | 25 | 5 | 6 |
M3's first answer was one of the five retrieved cards in 54 of 58 cases: the search defines the candidate list.
Compared with M2: when the relevant document was retrieved, M2 found 14 of 23 (61%); when the relevant card was retrieved, M3 found 27 of 33 (82%).

## Retrieval alone, no language model (rank the cards by keyword score, take the top 3)
| | Top 3 (58) | First (58) | Real reports top 3 (30) |
|---|---|---|---|
| Keyword ranking of full cards | 23 | 15 | 12 |
| Keyword ranking of cards without failure modes | 21 | 7 | 9 |
| M3 (Qwen2.5 7B with cards) | 33 | 19 | 13 |
On real reports, M3 (13) is barely above a plain keyword ranking of the cards (12); its advantage comes mainly from the constructed cases (20 vs 11). Keyword half only: the full hybrid ranking may be stronger.

Gains of M3 over M1: 16 cases; losses: 3 (C15, R25, R28).
