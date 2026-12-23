# LLM-guided assistant: first-message test

Model: qwen2.5:7b-instruct. 'confident & right' = the assistant claimed a diagnosis and its first part was correct.

## dev (43 cases)

| Version | Right first | Within 2 | Top 3 | Said 'confident' | Confident & right | Asked for more | Self-check revised | Used 'already replaced' |
|---|---|---|---|---|---|---|---|---|
| Symptom graph alone (thesis) | 28/43 (65 %) | 35/43 (81 %) | 39/43 (91 %) | - | - | - | - | - |
| New flow, no language model | 28/43 (65 %) | 35/43 (81 %) | 39/43 (91 %) | 8 | 6/8 | 35 | 0 | 0 |
| New flow with Qwen | 28/43 (65 %) | 34/43 (79 %) | 39/43 (91 %) | 10 | 6/10 | 33 | 0 | 0 |

Model answered for 43/43 cases; 1 model readings were rejected (not supported by the words).

| Case | Graph rank | Rules rank | Qwen rank |
|---|---|---|---|
| P01 | 1 | 1 | 1 |
| P02 | 1 | 1 | 1 |
| P03 | 2 | 2 | 2 |
| P04 | 3 | 3 | 3 |
| P05 | 1 | 1 | 1 |
| P06 | 1 | 1 | 1 |
| P07 | 1 | 1 | 1 |
| P08 | - | - | - |
| P09 | 1 | 1 | 1 |
| P10 | 1 | 1 | 1 |
| P11 | 1 | 1 | 1 |
| P12 | 1 | 1 | 1 |
| P13 | - | - | - |
| P14 | 1 | 1 | 1 |
| P15 | 1 | 1 | 1 |
| R01 | 1 | 1 | 1 |
| R02 | 1 | 1 | 1 |
| R03 | 1 | 1 | 1 |
| R04 | 2 | 2 | 1 |
| R05 | 1 | 1 | 1 |
| R06 | 1 | 1 | 1 |
| R07 | 3 | 3 | 3 |
| R08 | 1 | 1 | 1 |
| R09 | 3 | 3 | 3 |
| R10 | 1 | 1 | 2 |
| R11 | 1 | 1 | 1 |
| R12 | - | - | - |
| R13 | 2 | 2 | 3 |
| R14 | 1 | 1 | 1 |
| C01 | 2 | 2 | 2 |
| C02 | 1 | 1 | 1 |
| C03 | 1 | 1 | 1 |
| C04 | 1 | 1 | 1 |
| C05 | 2 | 2 | 2 |
| C06 | - | - | - |
| C07 | 2 | 2 | 2 |
| C08 | 3 | 3 | 3 |
| C09 | 2 | 2 | 2 |
| C10 | 1 | 1 | 1 |
| C11 | 1 | 1 | 1 |
| C12 | 1 | 1 | 1 |
| C13 | 1 | 1 | 1 |
| C14 | 1 | 1 | 1 |

## H (32 cases)

| Version | Right first | Within 2 | Top 3 | Said 'confident' | Confident & right | Asked for more | Self-check revised | Used 'already replaced' |
|---|---|---|---|---|---|---|---|---|
| Symptom graph alone (thesis) | 13/32 (41 %) | 19/32 (59 %) | 20/32 (62 %) | - | - | - | - | - |
| New flow, no language model | 12/32 (38 %) | 18/32 (56 %) | 20/32 (62 %) | 4 | 2/4 | 28 | 0 | 5 |
| New flow with Qwen | 14/32 (44 %) | 18/32 (56 %) | 19/32 (59 %) | 3 | 2/3 | 29 | 0 | 13 |

Model answered for 32/32 cases; 1 model readings were rejected (not supported by the words).
Note: batch H was already run once for the knowledge rules; this is a second look, not an independent test.

| Case | Graph rank | Rules rank | Qwen rank |
|---|---|---|---|
| H40 | 1 | 3 | 1 |
| H41 | - | - | - |
| H42 | 2 | 2 | 2 |
| H43 | 1 | 1 | 1 |
| H44 | 1 | 1 | 1 |
| H45 | 2 | 2 | - |
| H46 | - | - | - |
| H47 | 1 | 1 | 1 |
| H48 | 1 | 1 | 1 |
| H49 | - | - | - |
| H50 | 1 | 1 | 1 |
| H51 | 1 | 1 | 1 |
| H52 | 1 | 1 | 1 |
| H53 | 1 | 1 | 1 |
| H54 | - | - | - |
| H55 | - | - | - |
| H56 | - | - | - |
| H57 | 1 | 1 | 1 |
| H58 | 2 | 2 | 2 |
| H59 | - | - | - |
| H60 | - | - | - |
| H61 | 2 | 2 | 2 |
| H62 | - | - | - |
| H63 | - | - | - |
| H64 | - | - | - |
| H65 | 1 | 1 | 1 |
| H66 | 2 | 2 | 1 |
| H67 | - | - | - |
| H68 | 1 | 1 | 1 |
| H69 | 2 | 2 | 3 |
| H70 | 1 | 1 | 1 |
| H71 | 3 | 3 | 2 |

