# Rescoring analyses (no model runs; tools/rescore.py)

## A. Held-out results by evidence set and subset: exact part first (accepted part first)

Subset sizes: held-out 101; new 71 71; test_H 32; real 87; high-confidence labels 66; Voron 0.x (real) 40; Voron 0.x among new 71 24; constructed 14

| Configuration | held-out | new 71 | test_H | real | high-confidence labels | Voron 0.x (real) | Voron 0.x among new 71 | constructed |
|---|---|---|---|---|---|---|---|---|
| M5 failure model | 28/101 28 % (54) | 20/71 28 % (38) | 5/32 16 % (13) | 22/87 25 % (46) | 18/66 27 % (34) | 7/40 18 % (21) | 5/24 21 % (13) | 6/14 43 % (8) |
| M6 failure model + Qwen 2.5 7B (G) | 28/101 28 % (61) | 20/71 28 % (41) | 6/32 19 % (16) | 22/87 25 % (50) | 16/66 24 % (37) | 8/40 20 % (24) | 6/24 25 % (15) | 6/14 43 % (11) |
| M7 Qwen 2.5 32B, three steps | 34/101 34 % (56) | 22/71 31 % (35) | 10/32 31 % (16) | 26/87 30 % (44) | 18/66 27 % (28) | 12/40 30 % (22) | 8/24 33 % (13) | 8/14 57 % (12) |
| M7 Qwen 2.5 32B, no pack | 32/101 32 % (57) | 22/71 31 % (39) | 9/32 28 % (18) | 28/87 32 % (50) | 19/66 29 % (36) | 12/40 30 % (26) | 6/24 25 % (15) | 4/14 29 % (7) |
| M7 Qwen 2.5 32B, one call | 25/86 29 % (50) | 22/70 31 % (41) | 9/32 28 % (15) | 25/86 29 % (50) | 18/65 28 % (35) | 8/39 21 % (22) | 5/23 22 % (13) | - |
| M7 Qwen 2.5 32B + failure model | 33/101 33 % (63) | 21/71 30 % (42) | 6/32 19 % (15) | 26/87 30 % (51) | 19/66 29 % (37) | 11/40 28 % (25) | 6/24 25 % (16) | 7/14 50 % (12) |
| M7 Qwen3.5 27B, three steps | 36/101 36 % (61) | 23/71 32 % (39) | 10/32 31 % (15) | 29/87 33 % (51) | 20/66 30 % (36) | 17/40 42 % (29) | 11/24 46 % (17) | 7/14 50 % (10) |
| M9 27B + simulated log | 47/101 47 % (68) | 27/71 38 % (43) | 12/32 38 % (19) | 37/87 43 % (56) | 28/66 42 % (42) | 16/40 40 % (27) | 6/24 25 % (14) | 10/14 71 % (12) |
| M9 27B + 3 similar cases | 46/101 46 % (62) | 30/71 42 % (41) | 13/32 41 % (16) | 36/87 41 % (51) | 25/66 38 % (36) | 17/40 42 % (26) | 11/24 46 % (16) | 10/14 71 % (11) |
| Qwen3.5 27B, one call (F1) | 40/101 40 % (65) | 24/71 34 % (43) | 9/32 28 % (18) | 31/87 36 % (53) | 20/66 30 % (36) | 13/40 32 % (27) | 6/24 25 % (17) | 9/14 64 % (12) |
| Qwen3.5 9B, one call (F5) | 30/101 30 % (58) | 18/71 25 % (38) | 6/32 19 % (13) | 24/87 28 % (48) | 14/66 21 % (31) | 11/40 28 % (23) | 5/24 21 % (13) | 6/14 43 % (10) |
| Gemini 3.5 Flash Lite, one call | 46/101 46 % (70) | 31/71 44 % (45) | 14/32 44 % (18) | 38/87 44 % (57) | 28/66 42 % (41) | 16/40 40 % (28) | 9/24 38 % (16) | 8/14 57 % (13) |
| Nemotron 3 Ultra 550B, one call | 41/101 41 % (70) | 25/71 35 % (47) | 13/32 41 % (22) | 32/87 37 % (58) | 23/66 35 % (42) | 15/40 38 % (26) | 8/24 33 % (15) | 9/14 64 % (12) |

Configurations not run on every case are scored on the cases they answered (n shown per cell).
Voron 0.x: the reported machine is a Voron V0, V0.1 or V0.2 (Study 1 cases all are); cases from other printers or with an unspecified Voron model are excluded.
High-confidence: label strength 'high' (fix confirmed by the poster or other users).

## B. H3: advantage of M3 (cards, arm C) over M4 (generic guide, arm D) per guide-coverage group (Study 1, exact part in top 3)

**Qwen 2.5 7B**

| Coverage | n | M3 right | M4 right | M3 only | M4 only | Advantage (M3 − M4) / n | 95 % paired Newcombe interval |
|---|---|---|---|---|---|---|---|
| covered | 10 | 9 | 2 | 7 | 0 | +0.70 | +0.30 to +0.85 |
| partly | 16 | 8 | 4 | 4 | 0 | +0.25 | +0.04 to +0.43 |
| not covered | 32 | 16 | 8 | 10 | 2 | +0.25 | +0.05 to +0.42 |

Freeman-Halton exact test of the win balance across the three groups (discordant cases only): p = 0.668

**Llama 3.1 8B**

| Coverage | n | M3 right | M4 right | M3 only | M4 only | Advantage (M3 − M4) / n | 95 % paired Newcombe interval |
|---|---|---|---|---|---|---|---|
| covered | 10 | 7 | 0 | 7 | 0 | +0.70 | +0.29 to +0.89 |
| partly | 16 | 7 | 4 | 4 | 1 | +0.19 | -0.07 to +0.41 |
| not covered | 32 | 19 | 8 | 14 | 3 | +0.34 | +0.11 to +0.53 |

Freeman-Halton exact test of the win balance across the three groups (discordant cases only): p = 0.599

**Mistral 7B**

| Coverage | n | M3 right | M4 right | M3 only | M4 only | Advantage (M3 − M4) / n | 95 % paired Newcombe interval |
|---|---|---|---|---|---|---|---|
| covered | 10 | 5 | 2 | 3 | 0 | +0.30 | +0.01 to +0.53 |
| partly | 16 | 6 | 4 | 2 | 0 | +0.12 | -0.04 to +0.29 |
| not covered | 32 | 17 | 8 | 11 | 2 | +0.28 | +0.07 to +0.45 |

Freeman-Halton exact test of the win balance across the three groups (discordant cases only): p = 1.000

## C. Counterfactual: documented cause first on the 21 affected cases, by split

Development 9, held-out 12.

| Run | Development | Held-out | All |
|---|---|---|---|
| Qwen3.5 27B normal (F1, baseline) | 0/9 | 1/12 | 1/21 |
| Qwen3.5 27B modified (F3) | 5/9 | 8/12 | 13/21 |
| Qwen3.5 27B modified, three steps (F4) | 4/9 | 6/12 | 10/21 |
| Qwen3.5 9B modified (F6) | 4/9 | 9/12 | 13/21 |
| Gemini Flash Lite modified (G3) | 6/9 | 11/12 | 17/21 |
| Nemotron 550B modified (G3) | 5/9 | 10/12 | 15/21 |
