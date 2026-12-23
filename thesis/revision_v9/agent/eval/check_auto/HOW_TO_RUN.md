# Automatic-check test: how to run (Nemotron, about 15–30 minutes in total)

Open **PowerShell** in the `agent` folder (`C:\Users\rakes\Downloads\rag dataset\agent`) and paste these settings. They are the same as for the earlier Nemotron runs; put your own NVIDIA key where it says `paste-nvidia-key`, and never share the key.

```powershell
$env:PROVIDER="openai"
$env:OPENAI_BASE_URL="https://integrate.api.nvidia.com/v1"
$env:OPENAI_API_KEY="paste-nvidia-key"
$env:LLM_MODEL="nvidia/nemotron-3-ultra-550b-a55b"
$env:REASONING_EFFORT=""
$env:MAX_TOKENS_EXTRA="1000"
$env:EXTRA_BODY='{"chat_template_kwargs":{"enable_thinking":false}}'
$env:MIN_SECONDS_BETWEEN_CALLS="3"
$env:MAX_RETRIES="4"
$env:MAX_WAIT="60"
$env:CF_ANSWER_RULE="1"
$env:CF_OUT="nemotron_ultra"
$env:CF_SPLIT=""
$env:CF_ONLY=""
```

Then run the three tests, one after the other:

```powershell
py -3.12 tools\counterfactual_auto.py run H4
py -3.12 tools\counterfactual_auto.py run H5
py -3.12 tools\counterfactual_auto.py run H6
```

Each one is done when it reports **43 cases**. If one stops early (rate limit or network), run the same line again: finished cases are kept and only the missing ones are asked.

Finally, score:

```powershell
py -3.12 tools\check_auto_score.py
```

This writes `eval\check_auto\results.md`. Send me that file, plus `eval\nemotron_ultra\results_H4.csv`, `results_H5.csv` and `results_H6.csv`, and I'll analyse them.

**Do not edit** `eval\check_auto\checks_auto.json` or `checks_auto_mislead.json` before running; their checksums are fixed in `protocol.md`.
