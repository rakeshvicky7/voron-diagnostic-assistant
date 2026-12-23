# Nemotron 3 Ultra 550B on NVIDIA (free) – RR alone, about 30–60 minutes

1. Log in at https://build.nvidia.com/nvidia/nemotron-3-ultra-550b-a55b and click "Get API Key" (starts with nvapi-).
   Keep it private.
2. PowerShell in the `agent` folder:

```powershell
$env:PROVIDER="openai"
$env:OPENAI_BASE_URL="https://integrate.api.nvidia.com/v1"
$env:OPENAI_API_KEY="paste-key-here-without-brackets"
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
$env:CF_ONLY="affected"; py -3.12 tools\counterfactual.py run G3
$env:CF_ONLY="";         py -3.12 tools\counterfactual.py run G1
```

Done when it reports 21 cases (G3) and 144 cases (G1). If some are missing, run the same command again (finished cases
are kept). If the first case prints "Model server error", copy the message to Claude (not the key).
