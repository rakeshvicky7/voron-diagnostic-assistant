# Frontier-model test with Gemini Flash via the free Gemini API – protocol (written 7 Dec 2026, before any run)

Replaces the manual Gemini Pro plan (eval/gemini_pro) as the main frontier-model test: RR does not want to pay for API
credits, and Pro models are not available on the free API tier (official pricing page, checked 7 Dec 2026). The manual
Pro sheets remain optional.

## Questions
1. With the same knowledge pack and single-call prompt as Qwen3.5 27B (run F1), does a frontier-scale model localise the
   faulty part better, and does it fail on the same cases (in particular those coded "consistent with missing information")?
2. Does it follow the modified documentation (21 affected cases, as run F3)?

## Runs (tools/counterfactual.py, PROVIDER=openai, Gemini OpenAI-compatible endpoint)
- G3: modified pack, single call, the 21 affected cases (run first, small).
- G1: normal pack, single call, all 144 cases.
- Model: Gemini 4 Hydrogen (free tier: 5 requests/min, 250K tokens/min, 20 requests/day per project, seen in AI Studio
  on 7 Dec 2026); fallback for all three persons: Gemini 3.8 Flash. Exact model id and dates recorded.
- Split: three persons with their own free projects run shares 1/3, 2/3, 3/3 (CF_SPLIT; deterministic by sorted case id),
  7 + 48 calls each, about three days; the shares are merged for scoring.
- Settings: temperature 0, seed 42 where accepted, reasoning effort "low", JSON mode; the system prompt is the F1/F3
  prompt plus one sentence requiring the JSON answer (CF_ANSWER_RULE=1), because the API does not enforce the Ollama schema.
  No search or tools. Failed or rate-limited calls are not stored and are retried in the next session; the run may take
  several days within the free daily limits.

## Scoring
As F1/F3: exact part first (primary), accepted first, exact top 3; all 144, held-out 101, new 71, test_H; paired with
F1 (exact McNemar). G3: documented cause first / in top 3, usual cause first, baseline from G1 on the same 21 cases.
Misses are cross-tabulated with the case evidence coding (eval/cause_coding/case_evidence_coding.csv).

## Expectations stated in advance
- Gemini Flash scores at least as high as Qwen3.5 27B; most of its misses fall on cases coded "consistent with missing
  information", where Qwen also fails.
- It follows the modified documentation in most of the 21 affected cases.

## Limits
Flash, not the top Gemini model; model build not pinned; free-tier content may be used by Google (only public data is
sent); one extra sentence in the system prompt; possible training exposure to the public forum threads.

## Amendment (7 Dec 2026, before any run): completed in one day
- Part 1: Gemini 3.5 Flash Lite (15 requests/min, 500/day) runs G3 (21) and G1 (all 144) – full paired comparison with F1/F3.
- Part 2: Gemini 4 Hydrogen (20/day) runs the 51 decisive cases split over three persons (17 each): G3 = 21 affected
  cases; G1 = the 30 held-out cases whose Qwen3.5 27B miss was coded "consistent with missing information"
  (MISSING_INFO list in tools/counterfactual.py). Question for these 30: does a stronger model resolve them from the same
  report? Expectation: most remain unresolved on the exact part.
