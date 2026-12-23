# Frontier-model test with Gemini Pro (Google AI Studio, manual) – protocol (written 7 Dec 2026, before any run)

## Questions
1. Does a frontier model, given the same documentation (knowledge pack) and the same single-call prompt, localise the
   faulty part better than Qwen3.5 27B, and does it fail on the same cases? (RQ2; RR's goal 3)
2. Does a frontier model follow modified documentation that contradicts typical printer knowledge? (counterfactual, RQ2)

## Design
- Model: the Gemini Pro model offered in Google AI Studio under the Google AI Pro subscription; the exact model name and
  the date are recorded by each person. Three people (RR and two friends) use the same settings.
- Settings in AI Studio: temperature 0; system instruction = the provided file; Grounding with Google Search OFF; URL
  context, code execution and other tools OFF; structured output off; thinking left at the default and recorded (it cannot
  be switched off for Pro models). Each case is asked in a fresh, empty chat (no earlier cases in the history).
- Block A, normal documentation: all 144 cases. System instruction = the knowledge pack and role used for the Qwen single
  call (counterfactual run F1), plus one sentence requiring a JSON answer and no web search (needed because AI Studio does
  not enforce the answer schema as Ollama did). User message = the identical single-call prompt and case report.
- Block B, modified documentation: the 21 affected counterfactual cases with the modified knowledge pack (as run F3).
- Assignment: cases shuffled with a fixed seed (2026) and split 48 + 7 per person (tools/gemini_packets.py). Case IDs and
  labels are not shown in the sheets; the key stays with the author.

## Scoring (tools/gemini_score.py)
Exact part first (primary), accepted part first, exact part in top 3; all 144, held-out 101, new 71, test_H. Paired with
Qwen3.5 27B single call (F1) on the same cases, exact McNemar. Block B: documented cause first and in top 3, usual cause
first, other; baseline = block A answers on the same 21 cases. An answer without a valid ranking counts as wrong. Rows
where the person saw a search or grounding being used are reported and also scored without them.

## Expectations stated in advance
- Gemini Pro scores higher than Qwen3.5 27B on accepted parts; the gain on the exact part is smaller, and many misses
  remain where the first report does not contain the separating observation.
- Gemini Pro follows the modified documentation in most of the 21 affected cases.

## Limits
Manual procedure by three people; model build not pinned and may change between days; temperature 0 in AI Studio does
not guarantee identical answers; the system instruction carries one extra sentence compared with Qwen; Gemini was also
used earlier in the project for a blind check of the labels (a different task and prompt). Exploratory; every answer
is reported.
