# How to run the thinking-mode test on Kaggle

1. Kaggle > Datasets > New dataset > upload `thinking_upload.zip` (this folder). Name it e.g. `thinking-upload`.
2. Kaggle > Code > New notebook > File > Import notebook > `kaggle_thinking_test.ipynb` (this folder).
3. Right panel: Accelerator **GPU T4 x2**, Internet **On**, Input > Add Input > Your Datasets > `thinking-upload`.
4. Session 1: keep `PART = '1/2'`, click **Save Version > Save & Run All (Commit)**. When it finishes, open the version,
   Output panel > download `thinking_T1_p1.zip`.
5. Session 2: change to `PART = '2/2'`, commit again, download `thinking_T1_p2.zip`.
6. Send me both zip files. I score them with `python tools/thinking_test.py score` against F1 (thinking off).

Notes
- Expected time: several minutes per case (thinking writes up to 6,000 extra tokens), so about 4–10 hours per half.
- If a session stops early, run the same PART again: answers already in the zip are kept only if you add the previous
  `thinking_T1_p*.zip` contents back to `eval/thinking_test/`; otherwise that half restarts.
- No API key is needed. Do not change any other setting: the comparison with F1 depends on everything else being identical.
- Protocol and file checksums: `protocol.md`, `protocol.lock` (written before the run).
