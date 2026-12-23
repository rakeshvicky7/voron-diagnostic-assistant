# How to run the cards-without-failure-modes experiment (for RR)

Time: about 4 hours of laptop time (C about 1.5 h, CN about 1.5 h, A about 0.8 h). It runs by itself.
Your own work: about 15 minutes.

## 0. Before you start
- Plug in the laptop. Settings → System → Power: set "When plugged in, put my device to sleep after" to **Never** for tonight.
- Close heavy programs (browser with many tabs, games) so the GPU memory is free.
- Do not change `protocol.md` after you start the run.

## 1. Open PowerShell in the project folder
```
cd "C:\Users\rakes\Downloads\rag dataset\agent"
```

## 2. Check Ollama and record the model versions
```
ollama list
ollama list > eval\cn_control\ollama_list.txt
```
You should see `qwen2.5:7b-instruct` and `nomic-embed-text`. If one is missing: `ollama pull qwen2.5:7b-instruct` / `ollama pull nomic-embed-text`.
(The saved file also answers the reviewers' question about quantisation and model version.)

## 3. Make sure the settings are the same as in Study 1
```
Remove-Item Env:LLM_MODEL -ErrorAction SilentlyContinue
Remove-Item Env:PROMPT -ErrorAction SilentlyContinue
Remove-Item Env:STUB -ErrorAction SilentlyContinue
$env:OUT_TAG = "cn"
```
`OUT_TAG=cn` makes the run write to its own file (`eval\results_raw_cn.jsonl`), so the thesis results in `results_raw.jsonl` are never touched.
If you used `$env:NUM_GPU = ...` when you ran Study 1, set the same value now; otherwise leave it out.

## 4. Quick test (2 minutes)
```
py -3.12 src\agent.py --arm CN
```
Type a symptom, e.g. `The hotend fan does not spin`. You should get a JSON answer. Type Ctrl + C to stop.
(The first start prints "embedding 28 items for index CN (one-time)" – that is normal.)

## 5. Run the experiment
In the same PowerShell window (so OUT_TAG is still set):
```
py -3.12 src\run_eval.py --arms C CN A
```
- It prints one line per case, e.g. `CN R03 ['hotend_thermistor', ...] top3`.
- 174 runs in total (58 cases × 3 arms).
- If it stops (crash, sleep, Ctrl + C): open PowerShell again, repeat step 3 (including `$env:OUT_TAG = "cn"`), and run the same command. It continues where it stopped.
- If time is short, `--arms C CN` is the minimum; A can be run later with the same command.

## 6. When it has finished
```
py -3.12 eval\cn_control\analyse_cn.py
```
Copy what it prints, or just tell Claude "CN run finished". Claude reads `eval\results_raw_cn.jsonl`, checks the run and writes the result into Sections 5.3, 9.3 and 10.1.

## If something goes wrong
- "connection refused": Ollama is not running – open the Ollama app from the Start menu and retry.
- Very slow (more than 5 minutes per case): the model is running on the CPU; close other programs and retry.
- Any other error: copy the last 20 lines of the PowerShell window and send them to Claude.
