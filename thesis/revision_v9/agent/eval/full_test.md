# Full combined test: logs + all databases + language model + questions

101 held-out cases. The language model answered for 101/101 cases (understanding and arm G); the log is simulated (optimistic); ideal answers are an upper bound; 'ALL-realistic' uses a technician who knows only the forum-thread facts (real cases only).

| Condition | Right first | Within 2 checks | Top 3 |
|---|---|---|---|
| A graph only | 54/101 (53 %) | 71/101 (70 %) | 75/101 (74 %) |
| B + all databases | 56/101 (55 %) | 69/101 (68 %) | 75/101 (74 %) |
| C + language model | 57/101 (56 %) | 73/101 (72 %) | 83/101 (82 %) |
| D + log | 57/101 (56 %) | 69/101 (68 %) | 74/101 (73 %) |
| E + ideal answers | 66/101 (65 %) | 78/101 (77 %) | 84/101 (83 %) |
| ALL | 85/101 (84 %) | 91/101 (90 %) | 96/101 (95 %) |
| ALL-realistic (n=86) | 47/86 (55 %) | 66/86 (77 %) | 74/86 (86 %) |
| ALL without databases | 85/101 (84 %) | 89/101 (88 %) | 93/101 (92 %) |
| ALL without language model | 72/101 (71 %) | 80/101 (79 %) | 87/101 (86 %) |
| ALL without log | 75/101 (74 %) | 87/101 (86 %) | 92/101 (91 %) |
| ALL without answers | 59/101 (58 %) | 80/101 (79 %) | 88/101 (87 %) |
