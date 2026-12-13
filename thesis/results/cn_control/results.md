# Cards without failure modes (arm CN) – results (13 Dec 2026)

Run: one Kaggle session (T4), Ollama 0.40.22, qwen2.5:7b-instruct (ID 845dbda0ea48, Q4_K_M), nomic-embed-text (ID 0a109f422b47); files in `kaggle_output/`. Reproduced locally with `analyse_cn.py` (identical output).

**Deviation from protocol.** One CN case (C24) is missing: both attempts timed out after 30 minutes in Ollama (two HTTP 500 entries in `ollama_serve.log`) and the run skipped it. C and A answered all 58. C answered C24 incorrectly, so counting the missing CN answer as incorrect gives the same split as the 57 paired cases; counting it as correct gives 7 against 5 (p = 0.774). Conclusions are the same either way.

**Rerun agreement with Study 1.** C: 35 of 58 exact top-3 (33 on the laptop), same first choice in 55 of 58. A: 20 (20 on the laptop), same first choice in 57 of 58.

## Primary endpoint (exact top-3, 57 paired cases)
C 35, CN 32; C only 7, CN only 4; exact McNemar p = 0.549. No significant difference.

## Secondary
| Comparison | All (57) | Real (30) | Constructed (27) |
|---|---|---|---|
| C vs CN, exact top-3 | 35 vs 32 (7/4, p = 0.549) | 14 vs 13 (4/3, p = 1.000) | 21 vs 19 (3/1, p = 0.625) |
| CN vs A, exact top-3 | 32 vs 20 (15/3, p = 0.008) | 13 vs 9 (6/2, p = 0.289) | 19 vs 11 (9/1, p = 0.021) |
| C vs A, exact top-3 | 35 vs 20 (18/3, p = 0.001) | 14 vs 9 (7/2, p = 0.180) | 21 vs 11 (11/1, p = 0.006) |
| C vs CN, accepted top-3 | 46 vs 45 (4/3, p = 1.000) | 22 vs 23 | 24 vs 22 |
| C vs CN, exact top-1 | 19 vs 16 (6/3, p = 0.508) | 9 vs 6 | 10 vs 10 |

No answer without a valid component id in any arm. All tests supplementary and unadjusted.

## Reading (as fixed in protocol.md)
"No significant difference": the contribution of the failure modes is not established. CN kept most of the cards' gain over no documentation (32 against 35, with 20 for A), so in this run the gain came mainly from the documented facts and their grouping by component. With 11 discordant cases, the test could only detect a large difference; "no difference" is not equivalence.
