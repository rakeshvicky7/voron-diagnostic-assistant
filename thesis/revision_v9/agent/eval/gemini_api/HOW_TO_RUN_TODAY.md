# Gemini test – finished today (two parts, no payment)

Free limits from AI Studio: Gemini 4 Hydrogen 20 requests/day; Gemini 3.5 Flash Lite 15 requests/min and 500 requests/day.

## Part 1 – RR alone, about 35–45 minutes: Gemini 3.5 Flash Lite on everything (21 + 144 calls)
Once: Python 3.12, `py -3.12 -m pip install numpy openpyxl`, free API key from https://aistudio.google.com/apikey (no
billing). Check the exact model id of "Gemini 3.5 Flash Lite" with "Get code" in AI Studio. In PowerShell, in the `agent` folder:

```powershell
$env:PROVIDER="openai"
$env:OPENAI_BASE_URL="https://generativelanguage.googleapis.com/v1beta/openai/"
$env:OPENAI_API_KEY="<your key>"
$env:LLM_MODEL="<Flash Lite model id>"
$env:REASONING_EFFORT="low"
$env:MAX_TOKENS_EXTRA="2000"
$env:MIN_SECONDS_BETWEEN_CALLS="5"
$env:CF_ANSWER_RULE="1"
$env:CF_OUT="gemini_lite"
$env:CF_SPLIT=""
$env:CF_ONLY="affected"; py -3.12 tools\counterfactual.py run G3
$env:CF_ONLY="";         py -3.12 tools\counterfactual.py run G1
```
Done when it reports 21 cases and 144 cases. Send the folder `eval/gemini_lite`.

## Part 2 – RR and two friends in parallel, about 10 minutes each: Gemini 4 Hydrogen on the 51 decisive cases
The 21 modified-documentation cases + the 30 held-out cases where Qwen failed for lack of a separating observation;
17 calls per person (below the 20/day limit). Each person: Python, the unzipped package, their own free key, the exact
model id of "Gemini 4 Hydrogen". Person 1 uses `1/3`, person 2 `2/3`, person 3 `3/3`:

```powershell
$env:PROVIDER="openai"
$env:OPENAI_BASE_URL="https://generativelanguage.googleapis.com/v1beta/openai/"
$env:OPENAI_API_KEY="<your key>"
$env:LLM_MODEL="<Hydrogen model id>"
$env:REASONING_EFFORT="low"
$env:MAX_TOKENS_EXTRA="2000"
$env:MIN_SECONDS_BETWEEN_CALLS="15"
$env:CF_ANSWER_RULE="1"
$env:CF_OUT="gemini_hydrogen"
$env:CF_SPLIT="1/3"
$env:CF_ONLY="affected";    py -3.12 tools\counterfactual.py run G3
$env:CF_ONLY="missinginfo"; py -3.12 tools\counterfactual.py run G1
```
Done when it reports 7 cases (G3) and 10 cases (G1). Send the folder `eval/gemini_hydrogen`, renamed with the person number.

If the first call prints an error (400/404), send the message to RR before continuing.
