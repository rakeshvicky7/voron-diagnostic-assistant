# Gemini API run: gemini_lite (model gemini-3.5-flash-lite)

G1 answered 144 of 144 (missing: none); G3 answered 21 of 21; G1 answers without a valid part: 0.

| Set | n | Gemini exact first | Qwen3.5 27B (F1) exact first | Gemini accepted first | F1 accepted first | Gemini exact top 3 | F1 exact top 3 | Qwen3.5 9B (F5) exact first |
|---|---|---|---|---|---|---|---|---|
| all | 144 | 74 | 61 | 102 | 90 | 104 | 98 | 47 |
| held-out | 101 | 46 | 40 | 70 | 65 | 67 | 66 | 30 |
| new 71 | 71 | 31 | 24 | 45 | 43 | 45 | 45 | 18 |
| test_H | 32 | 14 | 9 | 18 | 18 | 19 | 20 | 6 |
| development | 43 | 28 | 21 | 32 | 25 | 37 | 32 | 17 |

- Paired with F1, exact first (n=144): Gemini only 20, Qwen only 7, exact McNemar p = 0.019
- Paired with F1, accepted first (n=144): Gemini only 23, Qwen only 11, exact McNemar p = 0.058

## Cases on which Qwen3.5 27B (three steps, held-out) failed, by coded cause: does Gemini get them right first?

| Coded cause of the Qwen miss | n (answered by Gemini) | Gemini exact first | Gemini accepted first |
|---|---|---|---|
| missing_info | 30 | 4 | 16 |
| reasoning | 8 | 3 | 5 |
| critique | 11 | 8 | 10 |
| extraction | 7 | 2 | 3 |
| label | 7 | 0 | 4 |
| knowledge | 1 | 0 | 1 |
| no_output | 1 | 1 | 1 |

Qwen F1 (single call) misses by case evidence status, and how many Gemini gets right first (exact):

- E: 10 F1 misses; Gemini exact first on 3
- K: 2 F1 misses; Gemini exact first on 0
- L: 8 F1 misses; Gemini exact first on 0
- M: 42 F1 misses; Gemini exact first on 8
- not coded: 21 F1 misses; Gemini exact first on 9

## Modified documentation (21 affected cases)

- Gemini, modified: documented cause first 17/21, in top 3 20, usual cause first 0, other 4
- Gemini, normal documentation (baseline): documented cause first 1/21, usual cause first 15
- Switched to the documented cause 16, away 0; McNemar p = 0.000
- For comparison, Qwen3.5 27B single call: documented first 13/21 (F3), 9B 13/21 (F6)

| Case | Mod | Doc cause | Gemini normal | Gemini modified | Qwen F3 |
|---|---|---|---|---|---|
| R06 | 1 | umbilical_wiring | habit | **doc** | **doc** |
| C02 | 1 | umbilical_wiring | habit | **doc** | **doc** |
| H03 | 1 | umbilical_wiring | habit | **doc** | **doc** |
| H09 | 1 | umbilical_wiring | habit | **doc** | **doc** |
| C03 | 2 | power_supply | habit | **doc** | **doc** |
| H61 | 2 | power_supply | umbilical_wiring | **doc** | **doc** |
| R17 | 2 | power_supply | **doc** | **doc** | **doc** |
| H20 | 2 | power_supply | umbilical_wiring | umbilical_wiring | umbilical_wiring |
| C06 | 3 | toolhead | firmware_config_macros | firmware_config_macros | firmware_config_macros |
| C07 | 3 | toolhead | habit | **doc** | **doc** |
| C05 | 4 | controller_board | habit | bed_thermistor | **doc** |
| H04 | 4 | controller_board | firmware_config_macros | **doc** | **doc** |
| C01 | 5 | umbilical_wiring | nozzle | slicer_settings | slicer_settings |
| C15 | 5 | umbilical_wiring | habit | **doc** | habit |
| H31 | 5 | umbilical_wiring | habit | **doc** | **doc** |
| C27 | 6 | firmware_config_macros | habit | **doc** | **doc** |
| R15 | 6 | firmware_config_macros | habit | **doc** | **doc** |
| P01 | 7 | dc_power_wiring | habit | **doc** | habit |
| C12 | 7 | dc_power_wiring | habit | **doc** | habit |
| R22 | 7 | dc_power_wiring | habit | **doc** | habit |
| H18 | 7 | dc_power_wiring | habit | **doc** | slicer_settings |
