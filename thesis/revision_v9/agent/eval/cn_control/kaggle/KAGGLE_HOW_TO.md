# Run the CN experiment on Kaggle (for RR)

Expected time: about 15 minutes of your work, then roughly 1–2 hours on Kaggle (it runs by itself).

Files in this folder:
- `cn_kaggle_package.zip` – the code, cards, test cases and protocol (upload as a Kaggle dataset). Contains no API keys.
- `cn_control_kaggle.ipynb` – the notebook.
- (`ziYQdmLq` is a leftover temp file from packing; you can delete it.)

## 1. Kaggle account (once)
kaggle.com → Settings → Phone verification (needed for GPU and internet). You did this before for the earlier Kaggle runs.

## 2. Upload the package as a dataset
1. kaggle.com → **Datasets** → **New Dataset**.
2. Drag in `cn_kaggle_package.zip` (Kaggle unpacks it).
3. Title: `cn-kaggle-package`, keep it **Private** → **Create**.

## 3. Open the notebook
1. **Code** → **New Notebook** → **File** → **Import Notebook** → choose `cn_control_kaggle.ipynb`.
2. Right panel → **Session options**: Accelerator = **GPU T4 x2**, Internet = **On**.
3. Right panel → **Add Input** → **Your Datasets** → `cn-kaggle-package`.

## 4. Quick test (about 10 minutes)
Run cells 1 to 5 one by one (Shift + Enter).
- Cell 3 downloads the models (about 5 GB) – wait until it finishes.
- Cell 5 prints a card **without** any "Failure mode" line and one answer (a JSON list of parts). If you see that, everything works.
If a cell shows an error, copy the red text and send it to Claude.

## 5. Run the whole thing in the background
Top right → **Save Version** → **Save & Run All (Commit)** → **Save**.
Kaggle now runs every cell on its own; you can close the browser. Check progress under **View Active Events**.

## 6. Download the results
When the version shows **Complete**: open it → **Output** → download `cn_results.zip`.
Save it to `C:\Users\rakes\Downloads\rag dataset\agent\eval\cn_control\` and tell Claude "CN results downloaded".

The zip contains: the raw answers (`results_raw_cn.jsonl`), the summary, the analysis printout, and the Ollama and model versions (this also answers the reviewers' quantisation question).

## Notes
- All three arms (C, CN, A) run in the same Kaggle session, as the protocol requires. The absolute numbers may differ slightly from Study 1 (different hardware); only the within-session comparison is used.
- Do not change `protocol.md` now; the Kaggle setting is already recorded in it.
- If the commit fails halfway, just commit again: the run resumes only within one session, so a new commit starts from the beginning (it is short enough).
