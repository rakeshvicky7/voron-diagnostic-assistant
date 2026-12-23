# Zero-check control on the 86 real-record cases

| Condition | Exact first | Top 3 | Accepted first |
|---|---|---|---|
| M7 first report only | 28 | 57 | 50 |
| Loop, 0 checks (starting ranking) | 34 | 58 | 50 |
| Loop R1, real-record answers | 34 | 58 | 48 |
| Loop R2, up to 6 asked | 36 | 59 | 47 |
| C1, all record symptoms | 35 | 61 | 44 |
| Loop, simulated answers | 52 | 69 | 65 |

R1 vs 0 checks (exact first): gained 4, lost 4, p = 1
R2 vs 0 checks (exact first): gained 7, lost 5, p = 0.774
C1 vs 0 checks (exact first): gained 11, lost 10, p = 1
simulated vs 0 checks (exact first): gained 18, lost 0, p = 7.63e-06
0 checks vs M7 (exact first): gained 12, lost 6, p = 0.238
Cases with >=1 answered check (R1): 21; first: 0 checks 8, R1 8, simulated 14
Cases with no answered check: 65; R1 first differs from 0 checks in 0
