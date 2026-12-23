# Case transitions between methods M1-M4 (Study 1, Qwen 2.5 7B, 58 cases)

Source: eval/results_raw.jsonl and eval/per_case_matrix.csv (saved answers with reasons, sources and tool traces; no new runs).

## Gained and lost cases (primary part)
| Step | Top 3: gained / lost | Top 1: gained / lost | Lost cases (top 3) |
|---|---|---|---|
| M1 -> M2 (RAG) | 7 / 4 | 5 / 2 | C03, C21, C26, R02 |
| M1 -> M3 (cards) | 14 / 1 | 7 / 4 | C15 |
| M2 -> M3 | 14 / 4 | 5 / 5 | C07, C15, C18, R03 |
| M3 -> M4 (generic guide) | 2 / 19 | 4 / 10 | C03, C06, C09, C11, C12, C13, C16, C17, C21, C24, C25, C26, R02, R04, R05, R07, R10, R11, R13 |

## Default answer when unsure (first choice = extruder motor; true cause in 3 of 58 cases)
| Method | First choice "extruder motor" | Answers that quote the retrieved text as the reason |
|---|---|---|
| M1 no documents | 22 of 58 | 1 |
| M2 documents (RAG) | 8 | 8 |
| M3 component cards | 4 | 0 |
| M4 generic guide | 15 | 9 |

## Patterns, with cases
1. M1 associates, it does not derive. Reasons restate the symptom and attach a common printer part; several are physically
   impossible (C03: a weak extruder motor "not providing enough torque to the heater cartridge"; C27: pauses because the
   heater "might be overheating"; C18: Z banding blamed on the extruder). Without machine knowledge the model falls back on a
   default part (extruder motor in 22 of 58 first choices).
2. M2 adopts whatever was retrieved. When the passage matches the symptom it helps (C07 z_endstop article, C27 runout sensor
   page, C18 Z rails page). When it does not, it overrides a correct M1 answer: C21 (ghosting) -> "Z rails ... as mentioned in
   the text_search results" from a bed-mesh page; C03 -> thermistor from the "PID Tune Hotend" section; C26 -> the fans
   themselves because the start-up page "mentions" them; C10 -> extruder gears with no source. The model does not weigh the
   passage against the symptom; it treats retrieved text as evidence.
3. M3 matches symptom words to failure-mode text. The cards add the failure vocabulary, which is why they help, but the model
   picks the card whose wording matches: C18 (horizontal lines) -> X/Y rails because their failure modes "mention periodic
   lines"; C07 and C01 -> bed carrier because its failure mode mentions "uneven first layer". When a card states a shared
   cause, the model uses it correctly (C26 -> umbilical wiring, which M1 and M2 missed).
4. M4 imports another machine's vocabulary. 7 of the 19 lost cases have no valid part at all; the others quote the generic
   guide ("The text mentions ...") and return to the default extruder motor (15 first choices).

## Reading
Across M1-M4 the model behaves as an associative matcher: it links symptom words to parts through whatever text it is given
(training associations, retrieved passages, card wording) and rarely reasons from how the machine works. Knowledge helps
when its wording happens to meet the symptom's wording, and misleads when it does not.
