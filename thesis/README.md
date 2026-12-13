# Thesis materials

This folder holds everything behind the M.Sc. thesis *Can AI Diagnose a Machine from Its Design Documentation? An Exploratory Study of Language-Model Methods, Their Behaviour and Their Limits* (Rakesh Ranjan Vejendla, IU International University of Applied Sciences, 2026).

The web assistant in the rest of this repository is the demo. This folder is the evidence: the code exactly as used in the experiments, the cases, the protocols and every stored model output.

## Check the numbers (about one minute, no GPU)

```
cd thesis
pip install openpyxl
python reproduce_all.py
```

It re-scores the stored outputs and prints PASS or FAIL for each main result of the thesis (Tables 5.2–5.3, 6.3–6.4, the stage funnel of Section 7.1, Sections 8.5–8.6, Table G.3, the label audit). No model is run. `REPRODUCE.md` lists, for every table and figure, the data file and script behind it.

## Folders

| Folder | Contents |
|---|---|
| `code/` | Snapshot of the research code used for the experiments (`src/`, `tools/`) and the knowledge it reads (`data/`: component cards, failure model, knowledge pack, connection graph, case files with checksums) |
| `evaluation/` | Study 1 test set and labels, documentation coding, review files of the constructed cases |
| `results/` | Stored outputs of every study and supplementary run, protocols written before the runs, label reviews and the label audit (with its dated addendum) |
| `notebooks/` | Kaggle notebooks used for the GPU runs |

## What is not here
- API keys (never stored; cloud runs read them from environment variables).
- The third-party generic troubleshooting guide used by arm M4 (copyright). Answers that quoted it are blanked; their scores are kept.
- The original CAD STEP file (download from VoronDesign; see the main README).
- Answer keys of blind tasks that are not needed for re-scoring.
- The thesis PDF will be added after the examination.

## Note on the cases
The 116 real cases are short paraphrases of public forum threads, each with its source link; usernames are not included. The 28 constructed cases are documented in `evaluation/` and Appendix C of the thesis.
