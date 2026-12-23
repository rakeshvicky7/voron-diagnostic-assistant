# How to run the Groq large-model probe on your laptop (about 2–3 days, a few minutes of your time per day)

1. Create a free account at https://console.groq.com and make an API key (API Keys -> Create). Keep it private:
   do not paste it into any chat or file in this folder.

2. Open PowerShell in the `agent` folder and set the settings for this window only:

```powershell
$env:PROVIDER="openai"
$env:OPENAI_BASE_URL="https://api.groq.com/openai/v1"
$env:OPENAI_API_KEY="<paste your key here>"
$env:LLM_MODEL="openai/gpt-oss-120b"
$env:REASONING_EFFORT="low"
$env:MAX_TOKENS_EXTRA="1500"
$env:MIN_SECONDS_BETWEEN_CALLS="30"
$env:R_TAG="_groq_oss120b"
```

3. Test one case first (stops after the first case is printed; press Ctrl+C):

```powershell
py -3.12 tools\test_reasoner.py dev --no-pack
```
   If the first line shows a part list such as `{'graph': 1, 'R': 2, ...}`, it works. If it says "Prompt too long" or
   "Model server error", copy the message to Claude.

4. Run it fully (same command). When the daily free limit is reached, the remaining cases print `'R': 'no answer'`
   quickly one after another; you can stop it then (Ctrl+C). Run the same command again the next day: finished cases are
   taken from the cache (no tokens used) and only the missing ones are asked. The run is complete when the final table
   says "The model answered 43/43 cases".

5. When it prints the final table, send these files to Claude:
   - eval/reasoner_dev_nopack_groq_oss120b.md and .csv
   - eval/reasoner_steps_dev_nopack_groq_oss120b.jsonl
