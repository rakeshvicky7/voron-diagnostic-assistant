# The 177 case–comparison pairs (reconstruction, 13 Dec 2026)

Source: saved outputs only (scripts `load.py`, `an.py` in this folder). Exact scoring.

Definition: for each of 18 ordered comparisons, count the cases that the first-named configuration ranked first correctly and the second did not, then look where the second had the confirmed part. For ten of the 14 pairs, the direction is 'usually weaker right, usually stronger wrong'; for the four pairs with similar accuracy (Qwen2.5 32B / Qwen3.5 27B, three steps / single call, Qwen3.5 27B single call / Gemini, Nemotron / Gemini) both directions are counted. A case can appear in several comparisons.

| Comparison (first right, second wrong) | Cases | Right only in first | Second had it at rank 2 | Second had it in top 3 |
|---|---|---|---|---|
| M5 vs Qwen3.5 27B three steps | 101 | 14 | 7 | 10 |
| Qwen2.5 32B vs Qwen3.5 27B, three steps | 101 | 11 | 7 | 9 |
| Qwen3.5 27B vs Qwen2.5 32B, three steps | 101 | 13 | 5 | 10 |
| Three steps vs single call, Qwen3.5 27B | 101 | 11 | 8 | 10 |
| Single call vs three steps, Qwen3.5 27B | 101 | 15 | 10 | 13 |
| M7 vs M7 + simulated log | 101 | 11 | 6 | 7 |
| M7 vs M7 + retrieved cases | 101 | 9 | 5 | 9 |
| Qwen3.5 27B single call vs Gemini (144) | 144 | 7 | 5 | 5 |
| Gemini vs Qwen3.5 27B single call (144) | 144 | 20 | 14 | 15 |
| Nemotron vs Gemini (144) | 144 | 9 | 5 | 5 |
| Gemini vs Nemotron (144) | 144 | 22 | 18 | 20 |
| Nemotron initial vs detailed report (86) | 86 | 3 | 0 | 2 |
| Gemini initial vs detailed report (85) | 85 | 9 | 4 | 6 |
| Qwen3.5 9B vs 27B (development) | 43 | 6 | 4 | 6 |
| Qwen3.5 35B-A3B vs 27B (development) | 43 | 3 | 2 | 3 |
| Single call vs three steps (development) | 43 | 5 | 3 | 4 |
| Without vs with pack (development) | 43 | 3 | 3 | 3 |
| Evidence labels vs reference (development) | 43 | 6 | 3 | 4 |
| **Total** | | **177** | **109** | **141** |

Note for the thesis text: the 141 of 177 refers only to these directions; for those ten pairs, the cases won by the usually stronger configuration are not counted.
