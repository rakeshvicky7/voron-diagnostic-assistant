# Gemini Pro test – instructions for each person (about 1.5–2 hours, can be split over days)

You get: your sheet `Gemini_cases_personX.xlsx` (55 rows) and the two files `SYSTEM_INSTRUCTION_A_normal.txt` and
`SYSTEM_INSTRUCTION_B_modified.txt`. Please do not look up the cases or discuss answers with the others.

## Set up once (Google AI Studio, https://aistudio.google.com, signed in with your Google AI Pro account)
1. Create a new prompt (chat).
2. Model: choose the Gemini **Pro** model. Write its exact name and today's date in the Notes column of your first row.
3. Run settings (right panel):
   - Temperature: **0**
   - **Grounding with Google Search: OFF**; URL context, code execution, function calling: OFF
   - Structured output: OFF
   - Thinking: leave as it is, but write the setting shown into the Notes of your first row
4. System instructions: open `SYSTEM_INSTRUCTION_A_normal.txt`, copy **all** of it, paste it into "System instructions".

## For every row of block A (rows with Block = A)
1. Make sure the chat is **empty** (clear the chat or start a new prompt with the same settings and system instruction).
2. Copy the whole cell in column D ("Message to paste") and send it.
3. Copy Gemini's answer (the JSON, e.g. `{"ranking": ["heat_creep", "nozzle_clog"]}`) into column E.
4. Column F: write `no`, or `yes` if Gemini showed any search or web sources.

## Block B (the last 7 rows, Block = B)
Replace the system instruction with **all** of `SYSTEM_INSTRUCTION_B_modified.txt`, keep the other settings, and do the same
for these rows (empty chat each time).

## If something goes wrong
- Gemini writes text around the JSON: paste everything into column E; the script finds the JSON.
- A daily limit message: stop and continue the next day with the same settings.
- Send the finished sheet back to RR. Do not change columns A–D.
