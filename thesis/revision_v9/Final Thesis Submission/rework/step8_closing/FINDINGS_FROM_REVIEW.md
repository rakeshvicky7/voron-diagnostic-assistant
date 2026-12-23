# Findings from the experiment-by-experiment review (22 Dec 2026) – analyses not stored in a separate results file

All numbers below were computed from the saved outputs of the study (no new model runs). Held-out = 101 cases, development = 43 cases,
Study 1 = 58 cases. "First" = confirmed component ranked first (exact); "top 3" = among the first three (exact).

## M2 – why retrieval lost five cases that M1 had found
M2 gained 8 and lost 5 faults against M1 (top 3). The five losses: C03 (irrelevant passages: controller fan, PETG, chamber heating; model
moved to the thermistor), C26 (passages about fans; model named the fans, not the shared umbilical cable; the relevant knowledge is a wiring
drawing), R02 (irrelevant passages; the answer is in the firmware configuration, not in M2's corpus), R25 (five endstop passages pulled the
answer to the endstop; Z rails dropped out), R28 (retrieved "verify thermistor" text made the model blame the thermistor although the report
says it had already been replaced). Pattern: the model moves towards the components named in the retrieved text, also when the text is
irrelevant (consistent with Shi et al., 2023, "Large language models can be easily distracted by irrelevant context", ICML).

## M2 – estimate of an ideal retriever (post hoc)
Using M2's success rate where the relevant document was retrieved (about 61%), perfect retrieval of existing links would give about 28 of 58
(top 3), about 30–31 with reranking, at most about 31–34 with drawings; first rank would stay below 40%. M3 cards already reached 33.
Note: M2 and M3 were planned together (H2 stated before Study 1); this estimate is a post hoc explanation, not the reason for M3.

## M5 – knowledge coverage
Share of cases in which the confirmed component has a failure mode that explains at least one symptom recognised in the report (P >= 0.5):
development 35/43 (81%), held-out 61/101 (60%). Mean recognised symptoms per report: development 2.3, held-out 3.1. With 3 or more recognised
symptoms, M5 was first in only 12 of 55 held-out cases (suspected false matches in longer reports).
Interpretation: the documentation-derived failure model fits the faults it was built around better than new faults; its strength lies in
choosing checks, not in ranking.

## M6 – correction of the thesis text
Section 3.3.2 / 6.3 say the prior boost came from "the agent of M3". The code (src/fmea/engine.py, line ~260: "Arm G ... proposes a top 3;
it becomes a prior boost"; tools/full_test.py) and the results ledger (column graph+G) show it came from arm G (graph RAG, Qwen2.5 7B),
run live on the 71 new held-out cases (eval/full_test_cache.json) and taken from the Study 1 run for test_B.
Arm G alone on the 101 held-out cases: first 23, top 3 54 (M5: 28 / 57; M7: 36 / 69); G vs M7 top 3: 11 vs 26, p = 0.02.

## M7 – what the language model adds beyond the knowledge pack
| Pack links a recognised symptom to the confirmed part? | Cases | M5 first | M7 first | M7 top 3 | Confirmed part among M7 initial candidates |
|---|---|---|---|---|---|
| Yes | 61 | 24 | 26 | 49 | 54 |
| No | 40 | 4 | 10 | 20 | 27 |
Where the pack covers the fault, M7 barely improves on the failure model; where it does not, the model's own knowledge and reading add
something (10 vs 4).

## M7 – self-critique and the examples in the critique prompt
The stage traces reproduce the thesis (first after check step 41, after self-critique 36). Self-critique changed the first choice in 47 of
100 answered cases. Changes towards the four components named as examples in the critique prompt (shared cable = umbilical wiring, power
supply, controller board, configuration): 3 fixed, 7 broken, 11 wrong to wrong. Other changes: 6 fixed, 7 broken, 13 wrong to wrong.
First choices among these four components: 35 after the check step, 42 after critique; they are the confirmed component in 33 cases.
M7 first-choice frequencies: umbilical wiring 19 (confirmed 11 times), firmware configuration 15 (17), power supply 6.

## M8 – instability as an uncertainty signal (development cases)
For each development case, the number of the five variations (9B, 35B-A3B, single call, evidence labels, no pack) whose first choice equals
the reference: 3–5 agree: 22 cases, reference correct in 15 (68%); 0–2 agree: 21 cases, correct in 7 (33%); Fisher's exact p = 0.03.
Note: the 35B-A3B is a mixture-of-experts model with about 3B active parameters; "capacity and architecture", not size alone.

## M9 – how similar past cases help
Retrieval reproduced exactly (46/101 first). Retrieved three cases include the confirmed component as a label: 52 cases, M7 22 -> M9 31;
do not include it: 49 cases, M7 14 -> M9 15. The label of the single most similar case alone (no model) gives 30/101 first.
97 of 101 retrievals included another held-out case (non-chronological). Contrast: a frequency prior from 43 development cases gave no gain
(rework step 6).

## Final check loop – comparison with the strongest baselines (held-out, reliable answers)
| Baseline | Baseline first | Loop first (61) gained/lost, p | Baseline top 3 | Loop top 3 (84) gained/lost, p |
|---|---|---|---|---|
| M7 Qwen3.5 27B, three steps | 36 | 29/4, < 0.001 | 69 | 15/0, < 0.001 |
| Qwen3.5 27B single call | 40 | 26/5, 0.0002 | 66 | 18/0, < 0.001 |
| Nemotron 3 Ultra | 41 | 26/6, 0.0005 | 78 | 10/4, 0.18 |
| Gemini 3.5 Flash Lite | 46 | 21/6, 0.006 | 67 | 21/4, 0.001 |

## Graph RAG – mechanism (Study 1 stored traces)
Right part among the 5 seed cards 38/58; reachable only via the upstream walk 9 more (47/58). All 5 gains over the cards (R11, C18, R18, R24,
R28) came via upstream candidates, 4 of them the umbilical cable. The model put an upstream candidate first in 3 cases, none correct.
Losses (R06, C06, C26) linked to the 2,000-character reservation for the upstream part. Graph: 28 nodes, 56 edges (33 by hand, 23 from the
firmware configuration).

## Counterfactual test – note
The hotend-fan modification was followed in 0 of 4 cases; consistent with Li et al. (2025, Findings of ACL): strong memorised associations
override supplied context.
