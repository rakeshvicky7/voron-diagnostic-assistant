# Thread-facts test – RR alone, about 30–40 minutes for both models (86 cases each)

PowerShell in the `agent` folder. Keys private, no brackets.

## 1. Nemotron 3 Ultra (NVIDIA)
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
py -3.12 tools\counterfactual.py run H1
```

## 2. Gemini 3.5 Flash Lite (same window: overwrite these lines)
```powershell
$env:OPENAI_BASE_URL="https://generativelanguage.googleapis.com/v1beta/openai/"
$env:OPENAI_API_KEY="paste-gemini-key"
$env:LLM_MODEL="gemini-3.5-flash-lite"
$env:REASONING_EFFORT="low"
$env:MAX_TOKENS_EXTRA="2000"
$env:EXTRA_BODY=""
$env:MIN_SECONDS_BETWEEN_CALLS="5"
$env:CF_OUT="gemini_lite"
py -3.12 tools\counterfactual.py run H1
```
Use the exact Flash Lite model id from the first run (eval/gemini_lite/steps_G1.jsonl shows "gemini-3.5-flash-lite").

Done when each reports 86 cases. If some are missing, run the same last line again.
