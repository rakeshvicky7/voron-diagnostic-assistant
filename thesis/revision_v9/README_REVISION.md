# Thesis revision analyses (v9) – reproduction package

Supplement to the M.Sc. thesis "Can AI Diagnose a Machine from Its Design Documentation?" (R. R. Vejendla, IU, 2026).
All numbers added in the revision are recomputed by the scripts below from stored model outputs. **No language model is called.**

## Layout
```
Final Thesis Submission/rework/   analysis scripts and their results (one folder per step)
agent/eval/, agent/src/           stored model outputs and the assistant code they need
voron-diagnostic-assistant-public/thesis/code/   failure model (engine) used by the scripts
prusa/                            Prusa replication kit and the valid run's outputs
```
Scripts find their data relative to their own location. To run them from elsewhere, set `THESIS_ROOT` to this folder.

## Contents added in version 2.0.0 (final submission, 23 December 2026)
- `Thesis_Vejendla_2026_final.pdf`: the submitted thesis (without the signed declaration page).
- `Final Thesis Submission/rework/step9_controls/loop_label_sensitivity.py`: label-sensitivity analysis of the check loop (Section 3.4.4, Appendix G); needs `agent/data/heldout_cases*.json` and `agent/evaluation/Test_Set_v2.xlsx`, both included.

## Requirements
Python 3.10+, `scipy`, `statsmodels` (only for some intervals), `openpyxl` (only for spreadsheets).

## Main scripts (thesis section → script → output)
| Section | Script | Output |
|---|---|---|
| 6.2, 6.4, 7.5, 8.2 | `rework/step9_controls/reproduce_findings.py` | `findings_reproduced.md` |
| 8.4 controls | `rework/step9_controls/controls.py` | `RESULTS_controls.md` |
| 8.4 bootstrap | `rework/step9_controls/bootstrap_ig_random.py` | `RESULTS_bootstrap.md` |
| 8.4 final batch | `rework/step9_controls/testH_controls.py` | `RESULTS_testH_controls.md` |
| 8.4 shortlist ablation | `rework/step9_controls/shortlist_ablation.py` | `RESULTS_shortlist_ablation.md` |
| 8.5 real-record control | `rework/step9_controls/controls_real.py` | `RESULTS_controls_real.md` |
| 9.1 check provenance | `rework/step9_controls/check_provenance.py` | `RESULTS_check_provenance.md` |
| 8.6 Prusa controls | `rework/step9_controls/prusa_controls.py <kit> <results> <out>` | `RESULTS_prusa_controls.md` |
| 8.6 Prusa bootstrap | `rework/step9_controls/prusa_bootstrap.py <kit> <results> <out>` | `RESULTS_prusa_bootstrap.md` |
| 3.4.4 label sensitivity | `rework/step9_controls/loop_label_sensitivity.py` | `RESULTS_loop_label_sensitivity.md` |
| 6.5 combining | `rework/step1_combining/comb.py` | `RESULTS_step1.md` |
| 8.4 check loop | `rework/step5_checkloop_sim/step5.py` | `RESULTS_step5.md` |
| 8.5 real-record answers | `rework/step7_real_answers/step7.py` | `RESULTS_step7.md` |

Prusa example: `python3 prusa_controls.py ../../../prusa/kit_dataset/kit ../../../prusa/results_valid_run /tmp/out`

Answer keys of blind checks are not included.
