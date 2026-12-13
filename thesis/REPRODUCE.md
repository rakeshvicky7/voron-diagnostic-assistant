# From thesis to files

Paths are relative to `thesis/`. "Checked" means `reproduce_all.py` recomputes the number and compares it with the thesis.

| Thesis | What | Data | Script | Checked |
|---|---|---|---|---|
| Table 3.10, Fig. 1 | Case sets (144 = 116 real + 28 constructed; 43 development, 101 held-out) | `results/case_ledger.csv`, `code/data/heldout_cases*.json` (+ `.lock` checksums), `evaluation/Test_Set_v2.xlsx` | – | via all held-out checks |
| Tables 5.1, C.1 | Documentation coding E1–E4 | `evaluation/RQ1_documentation_gap.csv` | – | – |
| Section 5.2 | Conversion audit (cards, failure modes, graph) | `code/data/kg/`, `code/data/graph/` | `code/tools/compare_manual_edges.py` | – |
| Tables 5.2, 5.3 | Study 1, M1–M4 and controls, three models, exact and accepted measure, Holm | `results/results_raw*.jsonl`, `evaluation/ground_truth.csv` | `code/src/run_eval.py` (runs), `reproduce_all.py` | yes |
| Section 5.3 | H3 by guide coverage, permutation test | `results/results_raw.jsonl`, `evaluation/Test_Set_v2.xlsx` | `code/tools/rescore.py` | – |
| Section 5.3 | Content control CF | `results/h2_control_raw_C.jsonl`, `results/h2_control_raw_CF.jsonl`, `results/h2_control_prereg.md` | `code/tools/h2_control.py` | yes |
| Section 5.3, Table 5.3 | Cards without failure modes | `results/results_raw_cn.jsonl`, `results/cn_control/` (protocol, Kaggle output, results) | `results/cn_control/analyse_cn.py` | yes |
| Tables 6.1, 6.2 | Failure model M5, probability sensitivity (accepted and exact) | `code/src/fmea/`, `results/sensitivity*.md` | `code/tools/sensitivity.py`, `code/tools/sensitivity_exact.py` | – |
| Tables 6.3, 6.4, Fig. 3 | Held-out configurations by case set | `results/case_ledger.csv`, `results/R_held_qwen35/`, `results/counterfactual/results_F1.csv`, `results/gemini_lite/`, `results/nemotron_ultra/`, `results/study_llm/D_logs`, `E_history` | `code/tools/rescore.py` | yes |
| Section 6.5 | Disputed labels, final batch without disputed labels | same as above | `code/tools/rescore.py`, `results/round5_analyses.md` | – |
| Section 7.1, Fig. 2 | Stage funnel and chance baseline | `results/R_held_qwen35/reasoner_steps_held_qwen35.jsonl` | `code/tools/trace_funnel.py` | yes |
| Section 7.2, Tables 7.1–7.2 | Failure categories and coder agreement | `results/cause_coding/` | `code/tools/cause_coding.py` | – |
| Section 7.4 | Self-critique | `results/R_held_qwen35/`, `results/R_dev_32b/` | – | – |
| Section 7.5, Table 7.5 | Model size, prompt and knowledge variations | `results/study_llm/A_sizes`, `B_prompt`, `C_repeats`, `results/study_llm/results.md` | `notebooks/kaggle_study_*.ipynb` | – |
| Section 7.6, Table G.1 | Counterfactual documentation | `results/counterfactual/` (protocol, packs, results, steps) | `code/tools/counterfactual.py`, `counterfactual_analyse.py` | – |
| Table 7.7 | Report wording and pack position | `results/` held-out outputs | `results/case_level/an.py` | – |
| Sections 8.2, 8.3 | Simulated logs, retrieved cases | `results/study_llm/D_logs`, `E_history` | `notebooks/kaggle_study_D_logs.ipynb`, `..._E_history.ipynb` | yes (first-rank counts) |
| Section 8.4 | Follow-up questions | `results/r_loop_qwen35/` | `code/tools/r_loop.py` | – |
| Sections 8.5, 8.6 | Detailed reports, targeted and misleading checks | `results/nemotron_ultra/`, `results/gemini_lite/`, `results/check_test/` | `code/tools/facts_score.py`, `check_score.py` | yes |
| Appendix G, check selection | Fixed vs selected checks | `results/diffcheck/` | `code/src/fmea/diffcheck.py` | – |
| Table G.3, Section 6.5 | 177 case–comparison pairs | `results/case_level/` (`g3_definition.json`) | `results/case_level/an.py` | yes |
| Section 3.4.2 | Engineer review, ChatGPT final-batch review, Gemini check, label audit | `results/engineer_review_*.xlsx`, `results/final_batch_adjudication_*.xlsx`, `results/second_reviewer.*`, `results/label_audit/` | `results/label_audit/analyse_audit.py` | yes |
| Appendix H | Worked example R15 | `results/R_held_qwen35/reasoner_steps_held_qwen35.jsonl`, `results/results_raw.jsonl` | – | – |

Re-running the models needs Ollama (local) or the Kaggle notebooks (GPU), and API keys for Gemini and Nemotron. Exact repetition is not guaranteed: Section 3.7.2 and 9.4 of the thesis report run-to-run differences.
