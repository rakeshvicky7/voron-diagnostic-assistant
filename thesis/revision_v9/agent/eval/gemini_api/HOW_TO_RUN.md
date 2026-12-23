# Free Gemini API test, split over three laptops (no payment, no billing account)

Free limits seen in AI Studio (7 Dec 2026): Gemini 4 Hydrogen / Gemini 3.8 Flash: 5 requests per minute, 250K tokens per
minute, **20 requests per day** per project. 165 calls split over three people = 55 calls each = **3 days, about 15 minutes
of running per day** (20 calls a day). All three must use the **same model**: `Gemini 4 Hydrogen` (newest free Flash-tier
model in the list; if it is not offered to someone, all three use `Gemini 3.8 Flash` instead).

## Once per person
1. Install Python 3.12 (python.org) if not installed, then in PowerShell: `py -3.12 -m pip install numpy openpyxl`
2. Unzip `gemini_split_package.zip` (from RR) and open PowerShell in its `agent` folder.
3. Create a free API key at https://aistudio.google.com/apikey (no billing). Keep it private.
4. In AI Studio, click "Get code" on a chat with the chosen model and copy its exact model id (e.g. `gemini-4-hydrogen`).

## Every day (same window settings each time)
Set the variables (person 1 uses `1/3`, person 2 `2/3`, person 3 `3/3`):

```powershell
$env:PROVIDER="openai"
$env:OPENAI_BASE_URL="https://generativelanguage.googleapis.com/v1beta/openai/"
$env:OPENAI_API_KEY="<your key>"
$env:LLM_MODEL="<exact model id>"
$env:REASONING_EFFORT="low"
$env:MAX_TOKENS_EXTRA="2000"
$env:MIN_SECONDS_BETWEEN_CALLS="15"
$env:CF_ANSWER_RULE="1"
$env:CF_OUT="gemini_api"
$env:CF_SPLIT="1/3"
```

Then run the modified-documentation share first (7 cases), then the normal share (48 cases):

```powershell
$env:CF_ONLY="affected"; py -3.12 tools\counterfactual.py run G3
$env:CF_ONLY="";         py -3.12 tools\counterfactual.py run G1
```

When the daily limit of 20 is reached, the script waits, retries and then skips the rest; stop it with Ctrl+C if it keeps
waiting. Next day: same settings, same two commands - finished cases are kept, only missing ones are asked.
Done when the last lines report **7 cases** (G3) and **48 cases** (G1).

## Send back
The folder `agent/eval/gemini_api` (steps_G1.jsonl, steps_G3.jsonl and the results_*.csv) to RR, renamed
`gemini_api_person1` / `_person2` / `_person3`.

If the first case prints an error ("Model server error 400/404"), send the message to RR.
