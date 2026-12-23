# Gap register – status before writing (22 Dec 2026)

Every experiment has been reviewed. Each gap is either CLOSED (analysed, result available), STATED (a limitation to write, with wording),
or DECIDED (a choice made by RR). Files in rework/ hold the evidence.

## 1. New results since v8 (all CLOSED)
| Topic | Result | File |
|---|---|---|
| M1 vs chance / frequency | 20/58 vs ~6 chance, 7 frequency (LOO); list-length effect across models | m1_baselines/RESULTS_m1_baselines.md |
| M2 retrieval quality | relevant document found for 22 of 43 faults with a documented link; model used it in 14 vs 11 without docs | m2_gaps/RESULTS_m2_gaps.md, retrieval_gold_hybrid.md |
| M2 citations | 17/58 cite a supporting document (11 correct); 16 of 58 codes AI-made, marked as such | m2_gaps/citation_check_armB_all58.csv |
| M2 drawings | manual 253 pp, 250 with drawings, 12,931 words (14%); 328/414 links from drawings | m2_gaps/RESULTS_m2_gaps.md |
| M2 losses | distraction by retrieved text (5 cases explained) | chat analysis, to be written in 5.3 |
| M3 search alone | 28/58 vs M3 33 (n.s.); real reports 13 vs 13; card used 84% vs passage 64% | m2_gaps/RESULTS_m3_gap3.md |
| M3 constructed bias | wording overlap 0.29 vs 0.18 (p = 0.009); no gain on later 16 real reports | m2_gaps/RESULTS_m3_gap1_constructed.md |
| M4 guide | below M1 (14 vs 20); fully covered faults 2/10 vs cards 9/10; 15 invalid answers | m2_gaps/RESULTS_m4_first_look.md |
| H3 coverage coding | blind re-coding kappa 0.50 | m4_coverage_check/RESULTS_H3_coverage_check.md |
| Graph RAG (G) | Study 1 34/58, best on real reports; held-out 23/54 (7B); graph walk widens held-out list 60 -> 83 | m2_gaps/RESULTS_G_heldout.md |
| M5 knowledge coverage | right part linked to a recognised symptom: dev 81%, held-out 60% | chat analysis, to be written in 6.2 |
| M6 correction | prior boost came from arm G, not M3 (engine.py l.260, full_test.py) | to be corrected in 3.3.2 / 6.3 |
| M7 beyond the pack | pack covers fault: M7 26 vs M5 24 first; not covered: 10 vs 4 | chat analysis, 6.4 |
| M7 critique bias | critique changed 47/100 first choices; moves to the 4 parts named in the prompt: 3 fixed / 7 broken | chat analysis, 7.4 |
| M8 instability | >=3 of 5 variants agree: 15/22 correct; <=2: 7/21 (p = 0.03) | chat analysis, 7.5 |
| M9 past cases | gain only where retrieved labels contain the answer (22 -> 31); nearest-case label alone 30 | chat analysis, 8.3 |
| Final loop vs strongest baselines | first: 61 vs Gemini 46 (21/6, p = 0.006); top 3: 84 vs Nemotron 78 (n.s.) | chat analysis, 8.7 |
| Final loop label sensitivity | holds without flagged labels (56/84 vs 35), high-evidence only (41/66 vs 20), real only, new 71, final batch (18/32 vs 10, p = 0.04) | step8_closing (table below) |
| Final loop, real-record answers | 34–36/86 vs 28 (n.s.); record answers 0.3 of 3 checks; reader errors | step7_real_answers/RESULTS_step7.md |
| Prusa replication | 26/32 vs 10/32 (16/0, p = 3.1e-05); robust to design, labels, named-part | prusa_review/PRUSA_VERIFICATION.md |

### Final loop – label sensitivity (exact first, reliable answers)
| Subset | n | M7 first | Loop first | M7 top 3 | Loop top 3 | gained/lost, p |
|---|---|---|---|---|---|---|
| All held-out | 101 | 36 | 61 | 69 | 84 | 29/4, 1.1e-05 |
| Without the 17 flagged labels | 84 | 35 | 56 | 63 | 73 | 25/4, 0.0001 |
| High-evidence labels only | 66 | 20 | 41 | 44 | 53 | 23/2, 1.9e-05 |
| Real reports only | 87 | 29 | 53 | 58 | 70 | 27/3, 8.4e-06 |
| New faults (test_C–H) | 71 | 23 | 43 | 48 | 59 | 23/3, 8.8e-05 |
| Final locked batch | 32 | 10 | 18 | 19 | 24 | 10/2, 0.039 |

### Headline numbers with 95% Wilson intervals (for 3.4.4 / results tables)
| Measure | Value |
|---|---|
| M1 top 3 (Study 1) | 20/58 = 34% [24–47] |
| M3 cards top 3 | 33/58 = 57% [44–69] |
| G graph RAG top 3 | 34/58 = 59% [46–70] |
| M5 first / top 3 | 28/101 = 28% [20–37] / 57/101 = 56% [47–66] |
| M7 first / top 3 | 36/101 = 36% [27–45] / 69/101 = 68% [59–77] |
| Single-call Qwen3.5 27B first | 40/101 = 40% [31–49] |
| Gemini first | 46/101 = 46% [36–55] |
| Nemotron first / top 3 | 41/101 = 41% [32–50] / 78/101 = 77% [68–84] |
| Oracle (best configuration per case) first | 66/101 = 65% [56–74] |
| Check loop first / top 3 | 61/101 = 60% [51–69] / 84/101 = 83% [75–89] |
| Prusa: LLM first / loop first / loop top 3 | 10/32 = 31% [18–49] / 26/32 = 81% [65–91] / 29/32 = 91% [76–97] |

## 2. Sections reviewed and found sound (minor additions only)
- Counterfactual test (3.3.4, 7.6): add Li et al. (2025) for the hotend-fan result (strong memory overrides context); keep the
  context-window confound statement; add the key message: the model follows documented modifications (13–17 of 21), which is what a
  modified machine requires.
- Detailed reports (8.5) and targeted check (8.6): keep; they are correctly framed as fault-informed; the facts were extracted with label
  knowledge (already stated).
- Larger models (6.5): keep; API model versions not fixed (already stated).

## 3. STATED limitations (write once, in 9.4)
1. Simulated answers in the check loop (upper bound); real-record answers not available in forum data; technician study needed.
2. Labels AI-assisted; independent human review only on 13 credited cases; AI audit 23/24; 17 flagged held-out labels (results hold without them).
3. Study 1 not on the held-out set (chronology; justification text agreed).
4. Constructed cases favour cards (overlap measured).
5. Failure model built after Study 1; coverage drops from 81% to 60% on new faults.
6. Symptom recognition quality not measured directly (false matches in longer reports suspected).
7. Thinking mode not evaluated (decided: skipped).
8. Pack layout and retrieval settings not optimised; position effect confounded.
9. Run-to-run and environment dependence (19/32 after model-file change).
10. Prusa: same assistant built the model and prepared the cases; 32 cases; reports often name the part.
11. Forum data bias; one main machine plus one replication family.

## 4. DECIDED
- Thinking-mode test: skipped (limitation 7).
- Study 1: justified, not rerun.
- Prusa labels: left as prepared (RR's decision); limitation 10.

## 5. Errors in v8 to fix while writing
- M6 input described as M3 (is arm G).
- Graph RAG missing.
- Study list / Table 4 without the final experiment and Prusa.
- Corpus table: guide is "74 sections", not "1 table".

Status: no open analysis gap remains. Ready to write.
