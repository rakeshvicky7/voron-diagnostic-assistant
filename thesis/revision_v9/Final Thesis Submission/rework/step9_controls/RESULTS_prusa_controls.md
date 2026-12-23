# Prusa controls (prior=rank; held 32, dev 9)

| Condition | Held first | Held top 3 | Dev first |
|---|---|---|---|
| LLM alone (final top 3) | 10 | 26 | 4 |
| Loop, 0 information-gain checks | 14 | 27 | 5 |
| Loop, 1 information-gain checks | 20 | 28 | 7 |
| Loop, 2 information-gain checks | 24 | 28 | 7 |
| Loop, 3 information-gain checks | 26 | 29 | 8 |
| Loop, 1 random checks (mean of 50) | 15.7 | 27.2 | – |
| Loop, 2 random checks (mean of 50) | 16.7 | 27.8 | – |
| Loop, 3 random checks (mean of 50) | 18.3 | 28.3 | – |

3 IG checks vs 0 checks (held first): gained 12, lost 0, p = 0.00049
0 checks vs LLM alone (held first): gained 5, lost 1, p = 0.22
IG 3 checks (26) beat random 3 checks in 50 of 50 draws
LLM shortlist first-listed part correct (held): 14; equals 0-check result in 32 of 32
