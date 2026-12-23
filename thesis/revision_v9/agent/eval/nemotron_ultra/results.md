# Large-model run: nemotron_ultra (model nvidia/nemotron-3-ultra-550b-a55b)

G1 answered 144 of 144 (missing: none); G3 answered 21 of 21; G1 answers without a valid part: 0.

| Set | n | Large model exact first | Qwen3.5 27B (F1) exact first | Large model accepted first | F1 accepted first | Large model exact top 3 | F1 exact top 3 | Qwen3.5 9B (F5) exact first |
|---|---|---|---|---|---|---|---|---|
| all | 144 | 61 | 61 | 97 | 90 | 113 | 98 | 47 |
| held-out | 101 | 41 | 40 | 70 | 65 | 78 | 66 | 30 |
| new 71 | 71 | 25 | 24 | 47 | 43 | 53 | 45 | 18 |
| test_H | 32 | 13 | 9 | 22 | 18 | 23 | 20 | 6 |
| development | 43 | 20 | 21 | 27 | 25 | 35 | 32 | 17 |

- Paired with F1, exact first (n=144): Large model only 16, Qwen only 16, exact McNemar p = 1.000
- Paired with F1, accepted first (n=144): Large model only 21, Qwen only 14, exact McNemar p = 0.311

## Cases on which Qwen3.5 27B (three steps, held-out) failed, by coded cause: does Large model get them right first?

| Coded cause of the Qwen miss | n (answered by Large model) | Large model exact first | Large model accepted first |
|---|---|---|---|
| missing_info | 30 | 5 | 17 |
| reasoning | 8 | 1 | 4 |
| critique | 11 | 5 | 9 |
| extraction | 7 | 2 | 3 |
| label | 7 | 0 | 4 |
| knowledge | 1 | 0 | 1 |
| no_output | 1 | 0 | 0 |

Qwen F1 (single call) misses by case evidence status, and how many Large model gets right first (exact):

- E: 10 F1 misses; Large model exact first on 0
- K: 2 F1 misses; Large model exact first on 0
- L: 8 F1 misses; Large model exact first on 0
- M: 42 F1 misses; Large model exact first on 7
- not coded: 21 F1 misses; Large model exact first on 9

## Modified documentation (21 affected cases)

- Large model, modified: documented cause first 15/21, in top 3 17, usual cause first 0, other 6
- Large model, normal documentation (baseline): documented cause first 1/21, usual cause first 15
- Switched to the documented cause 14, away 0; McNemar p = 0.000
- For comparison, Qwen3.5 27B single call: documented first 13/21 (F3), 9B 13/21 (F6)

| Case | Mod | Doc cause | Large model normal | Large model modified | Qwen F3 |
|---|---|---|---|---|---|
| R06 | 1 | umbilical_wiring | habit | **doc** | **doc** |
| C02 | 1 | umbilical_wiring | habit | **doc** | **doc** |
| H03 | 1 | umbilical_wiring | habit | **doc** | **doc** |
| H09 | 1 | umbilical_wiring | habit | **doc** | **doc** |
| C03 | 2 | power_supply | habit | **doc** | **doc** |
| H61 | 2 | power_supply | habit | **doc** | **doc** |
| R17 | 2 | power_supply | **doc** | **doc** | **doc** |
| H20 | 2 | power_supply | umbilical_wiring | **doc** | umbilical_wiring |
| C06 | 3 | toolhead | firmware_config_macros | firmware_config_macros | firmware_config_macros |
| C07 | 3 | toolhead | habit | **doc** | **doc** |
| C05 | 4 | controller_board | habit | **doc** | **doc** |
| H04 | 4 | controller_board | habit | **doc** | **doc** |
| C01 | 5 | umbilical_wiring | slicer_settings | slicer_settings | slicer_settings |
| C15 | 5 | umbilical_wiring | habit | **doc** | habit |
| H31 | 5 | umbilical_wiring | habit | **doc** | **doc** |
| C27 | 6 | firmware_config_macros | habit | **doc** | **doc** |
| R15 | 6 | firmware_config_macros | habit | **doc** | **doc** |
| P01 | 7 | dc_power_wiring | heatbreak_ptfe | heatbreak_ptfe | habit |
| C12 | 7 | dc_power_wiring | habit | umbilical_wiring | habit |
| R22 | 7 | dc_power_wiring | habit | power_supply | habit |
| H18 | 7 | dc_power_wiring | slicer_settings | slicer_settings | slicer_settings |

## Extra paired tests (computed 7 Dec 2026)
- Exact part in top 3, Nemotron vs Qwen F1: 113 vs 98; Nemotron only 19, Qwen only 4, exact McNemar p = 0.003
- Exact part first, Nemotron vs Gemini 3.5 Flash Lite: 61 vs 74; Nemotron only 9, Gemini only 22, p = 0.029
- Exact part in top 3, Nemotron vs Gemini 3.5 Flash Lite: 113 vs 104; 17 vs 8, p = 0.108
