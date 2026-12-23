# Step 7 – check loop with answers from the real thread record (86 held-out cases with thread facts)

| Condition | Exact first | Top 3 | Accepted first | Checks asked / answered per case | vs M7 first (gained/lost, p) |
|---|---|---|---|---|---|
| M7 first report only (Qwen3.5 27B) | 28 | 57 | 50 | – | – |
| Loop, simulated answers (step 5) | 52 | 69 | 65 | – | 27/3, p = 8.43e-06 |
| Loop R1, real-record answers (primary) | 34 | 58 | 48 | 3.0 / 0.3 | 14/8, p = 0.286 |
| Loop R2, real-record answers, up to 6 asked | 36 | 59 | 47 | 5.9 / 0.5 | 17/9, p = 0.169 |
| Control C1, all record symptoms, no check selection | 35 | 61 | 44 | – | 18/11, p = 0.265 |

R1: cases by number of answered checks: {0: 65, 1: 18, 2: 3}
Symptoms recognised in the record per case: mean 5.8
R1 vs C1 (exact first): 6/7, p = 1
First three checks of R1: real answer unknown 234, agrees with the simulated answer 10, disagrees 14
