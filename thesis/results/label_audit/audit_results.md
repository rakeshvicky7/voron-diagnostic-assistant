# Supplementary AI label audit – reproduced results

Reviewer: GPT-6.2 (high reasoning effort, temporary chat, web browsing); see ADDENDUM_2026-12-13.md.

## Prespecified endpoints (protocol.md)

- Cases: 30 (15 misses, 15 hits); unresolved in Step 1 ('unclear' / 'not confirmed'), excluded as specified: 6 (H34, H39, H02, H13, H28, H08; 2 misses, 4 hits)
- Primary agreement (blind part = primary label): 23/24 = 95.8% (Wilson 95% CI 79.8–99.3%)
- Blind part within the accepted set: 24/24
- Cohen's kappa (blind part vs primary label, 24 cases): 0.953
- Misses: 12/13; hits: 11/11; two-sided Fisher exact p = 1.000
- Step 2 verdicts: agree 7, agree with primary but not all alternatives 16, disagree 1, cannot judge 6
- Disagreements on the primary: H69: label part_cooling_fan, blind toolhead

## Sensitivity: three-step Qwen3.5 27B, held-out cases (exact first / accepted first)

| Analysis | Exact first | Accepted first | n |
|---|---|---|---|
| Original (thesis) | 36 | 61 | 101 |
| Prespecified: without the disputed primary label (H69) | 36 | 61 | 100 |
| Exploratory: also without the six unresolved cases | 32 | 56 | 94 |
| Exploratory: alternatives challenged in Step 2 removed | 36 | 58 | 101 |

Challenged alternatives that changed first-rank credit: H55, H66, H19.

The original results are not changed; no label was edited. The audit does not establish human inter-rater reliability and does not show that labels are equally reliable for misses and hits (small samples).
