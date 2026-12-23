# Large-model probe on the Groq free tier – protocol (written 6 Dec 2026, before any run)

## Question
Does a much larger language model already hold the diagnostic knowledge that the smaller Qwen models lack, when neither
is given the printer's documentation? (RR's goal 2: does the model know engineering diagnosis beforehand?)

## Why this design
The Groq free plan allows openai/gpt-oss-120b with 8,000 tokens per minute and 200,000 tokens per day (official rate-limit
page, checked 6 Dec 2026). The full knowledge pack (about 14,000 tokens) exceeds the per-minute limit, so the configuration
with documentation (M7 with pack) cannot be run. The run without documentation (answer vocabulary only, about 1,500 tokens)
fits. It has an exact counterpart already run with identical prompts: Qwen3.5 27B, three steps, no pack, 43 development
cases (eval/study_llm/B_prompt/eval/reasoner_dev_nopack_s4.*), and the reference with pack (Study 3).

## Run
- Model: openai/gpt-oss-120b on Groq (mixture of experts, about 117B parameters in total, about 5B active per token;
  a reasoning model, reasoning effort set to "low"; its hidden reasoning cannot be switched off, unlike Qwen3.5 with
  thinking off – this difference is reported).
- Configuration: arm R, three steps, no knowledge pack (tools/test_reasoner.py dev --no-pack), temperature 0, seed 42,
  JSON mode; same prompts and answer vocabulary as the Qwen run.
- Cases: the 43 development cases, all of them; run over 2–3 days if the daily token limit is reached (answers are cached,
  so the run resumes).
- Nothing is tuned between runs; every case is reported; a case without valid output counts as wrong.

## Comparisons (paired, same 43 cases)
1. gpt-oss-120b no pack vs Qwen3.5 27B no pack: exact part first, top 3 (and with accepted alternatives).
2. gpt-oss-120b no pack vs Qwen3.5 27B with pack (Study 3 reference): does size replace documentation?
3. Error profile: the misses of both no-pack runs coded with the six categories of Section 3.6.2; stage funnel.

## Expectations stated in advance
- The larger model scores higher without documentation than Qwen3.5 27B without documentation (more general knowledge).
- It does not reach the Qwen3.5 27B result with documentation on the exact part, because machine-specific facts
  (pins, values, this printer's parts) are not in its training in usable form.
- Its remaining misses are mostly "consistent with missing information", not reasoning errors.

## Limits
One model, one provider, 43 development cases (not held-out); exploratory. Model build on Groq is not controllable;
the answers are stored. Results are reported whatever they are.
