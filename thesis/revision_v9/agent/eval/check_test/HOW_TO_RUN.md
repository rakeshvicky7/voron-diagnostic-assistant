# One-check test – Nemotron, about 5–10 minutes (43 cases)

PowerShell in the `agent` folder, same settings as the Nemotron runs:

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
py -3.12 tools\counterfactual.py run H2
```

Done when it reports 43 cases. If some are missing, run the last line again.
