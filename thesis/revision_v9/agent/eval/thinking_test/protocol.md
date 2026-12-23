# Protocol – thinking-mode test (written 22 Dec 2026, before any run)

## Question
Does Qwen3.5 27B localise more faults when its thinking mode is switched on? In all thesis runs it was off (Section 4.2).

## Design
- Comparison: T1 (thinking ON) against the existing run F1 (thinking OFF), single call, normal knowledge pack.
- Everything except the thinking switch is identical to F1: same pack, system message, user prompt (R.DIRECT + first report),
  JSON schema of failure-mode ids, temperature 0, seed 42, context window (R.CTX). Model: qwen3.5:27b in Ollama on Kaggle (2 x T4).
- Extra token budget for thinking: 6,000 (THINK_BUDGET). Answer budget as in F1 (300).
- Cases: the 101 held-out cases, run once (optionally split in two halves for two sessions). No design choice is made on them.
- Script: tools/thinking_test.py (run, score). The original counterfactual.py is not changed.

## Outcomes (fixed now)
- Primary: exact first rank on the 101 held-out cases, T1 vs F1, paired exact McNemar test, two-sided, alpha 0.05.
- Secondary: exact top 3, accepted first; time and tokens per case.
- A case without a valid answer, or stopped at the token limit, counts as a miss and is reported separately.
  If more than 10% stop at the limit, this is stated as a limitation of the budget.

## Interpretation (fixed now)
- No significant gain: supports the thesis argument that the limit is the information in the report, not the reasoning effort.
- Significant gain: reported as a finding; the discussion (9.1, 9.4) is revised accordingly.
- Either way the result is reported. F1 (thinking off) was run earlier, so its run-to-run variation is a known caveat.
