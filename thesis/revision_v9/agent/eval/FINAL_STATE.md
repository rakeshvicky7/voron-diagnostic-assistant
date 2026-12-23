# Final state of the experiments (frozen 29 Nov 2026)

No further experiments. Everything below is the evidence base for writing. The readable summary of all numbers is the
"Thesis results fact sheet" (claude.ai doc); each number there names its source file in eval/.

## Frozen system components
| Component | File(s) | State |
|---|---|---|
| Unified knowledge database (31 parts, 67 failure modes, 106 symptoms, 625 wordings, 348 links, 257 fixes, 414 connections) | data/voron_knowledge.db, tools/build_unified_db.py, src/fmea/knowledge.py | frozen; engine gives identical rankings to the earlier Python files |
| Symptom graph (FMEA, Bayes, question selection) | src/fmea/engine.py | thesis version = defaults (F_V2, F_UP, F_CFG off) |
| Intent check, LLM orchestrator | src/fmea/intent.py, src/fmea/orchestrator.py | frozen |
| Arm R (analyse - check - self-critique) | src/fmea/reasoner.py | frozen; R_PACK=none for the contamination check |
| Simulated logs + log reader | src/twin/sim_log.py, src/twin/diagnose.py:from_log | v2 |
| Virtual printer v2 + twin diagnosis | src/twin/virtual_printer.py, heat_power.py, diagnose.py (v1 in src/twin/archive_v1/) | v2 frozen (eval/twin_v2_changes.md) |
| Repair assistant (UI) | src/assistant_v2/server.py, static/repair.html | language-model switch, intent check, LLM-guided mode |

## Case sets
Development 43 (practice 15 + test_A 28). Held-out 101 (test_B to test_H); batch H (32) locked by sha256 before any run.
86 held-out real cases have thread facts (eval/thread_facts/all_facts.json; full reports evaluation/full_reports.json).
Walkthrough cards W01-W10 (evaluation/walkthrough_key.json, locked).

## Result files (by question)
| Question | File |
|---|---|
| Knowledge-source arms A-G, three models | eval/summary_three_models_v2.csv, eval/Results_Analysis_Notes.md, eval/ai_review_sensitivity.md |
| Symptom graph dev / held-out / batch H | eval/orchestrator_test.md, eval/waterfall.md, eval/test_H_results.md |
| What information adds (logs, answers, LLM, databases) | eval/waterfall.md, eval/full_test.md |
| Arm R 7B / 32B, contamination check, trace funnel | eval/reasoner_dev.md, eval/reasoner_held_32b.md, eval/reasoner_held_nopack.md, eval/trace_funnel_*.md |
| Well-explained reports vs first message | eval/full_reports_qwen2.5_32b-instruct.md |
| Fusion and agreement | eval/top3_selection.md |
| Twin: ideal, walkthrough, real | eval/twin_diagnosis_ideal.md, eval/twin_walkthrough.md, eval/twin_real_dev.md, eval/twin_real_held.md, eval/twin_rerank.md |
| Robustness: sensitivity, second reviewer, reader experiments | eval/sensitivity.md, eval/second_reviewer.md, eval/v2_reader_test.md, eval/semantic_test.md |
| Components: intent, orchestrator, twin validation, manual pictures | eval/intent_test.md, eval/orchestrator_test.md, eval/twin_validation.md, eval/manual_vision_edges.md |
| Self-walkthrough | claude.ai doc "Self-walkthrough: 10 scenario cards" |

## Decisions recorded
- The final locked batch was not collected; the fusion/agreement result is reported as post-hoc (standard rules, not tuned).
- Earlier twin-log results (waterfall step 2, full combined test) used twin v1.
- Known gaps: host-computer model narrow; no real sensor logs or images tested; no human expert or user study.
