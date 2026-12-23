# Larger-model test with Nemotron 3 Ultra 550B (NVIDIA free endpoint) – protocol (written 7 Dec 2026, before any run)

Replaces Part 2 of eval/gemini_api/protocol.md (Gemini 4 Hydrogen: only 1 of 51 answers stored because of repeated 503
overload errors and the 20 requests/day limit). Qwen3.5 397B was checked first, but its NVIDIA free endpoint is marked
"Deprecated" (build.nvidia.com, 7 Dec 2026); GLM-5.3 likewise. Nemotron 3 Ultra shows "Free Endpoint: Available".

## Question
Same as the Gemini test: with the same knowledge pack and single-call prompt as Qwen3.5 27B (run F1), does a much larger
open model (550B total, 55B active parameters) localise the faulty part better, and does it still fail on the 30 held-out
cases coded "consistent with missing information"? Does it follow the modified documentation (21 affected cases)?

## Runs (tools/counterfactual.py, PROVIDER=openai, https://integrate.api.nvidia.com/v1)
- Model id: nvidia/nemotron-3-ultra-550b-a55b. G3: modified pack, 21 affected cases. G1: normal pack, all 144 cases.
- Settings: temperature 0, seed 42 where accepted, thinking off (chat_template_kwargs enable_thinking=false, as the Qwen
  runs), CF_ANSWER_RULE=1. The endpoint does not support structured output, so the JSON answer is taken from the text
  (same parser as all other runs). Failed calls are not stored and are retried.

## Scoring
As the Gemini test (tools/gemini_api_score.py): exact part first (primary), accepted first, exact top 3; all 144,
held-out 101, new 71, test_H; paired with F1 (exact McNemar); cross-tabulated with the case evidence coding.

## Expectations stated in advance
- Scores at least as high as Qwen3.5 27B; most of the 30 missing-information cases remain unsolved on the exact part.
- Follows the modified documentation in most of the 21 affected cases.

## Limits
Different model family from Qwen (not a within-family size step); free endpoint build not pinned; possible training
exposure to the public forum threads; only public data is sent.
