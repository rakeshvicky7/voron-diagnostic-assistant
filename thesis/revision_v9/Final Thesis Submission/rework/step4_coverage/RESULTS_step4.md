# Step 4 – Shortlist coverage for Qwen3.5 27B (offline, 21 Dec 2026)

Question: before any new run, how often is the confirmed part on the shortlist that the check loop starts from?
Data: saved outputs only (first owner report). Split as in step 1: development 43, held-out 101.
Script: `cov.py`; per-case shortlists: `shortlists.json`.

| Shortlist | Dev exact (43) | Dev accepted | Held exact (101) | Held accepted | Mean size (held) |
|---|---|---|---|---|---|
| Q27 single call, top 3 | 32 | 36 | 66 | 86 | 2.8 |
| M7 (3 steps), final top 3 | 32 | 37 | 69 | 88 | 2.9 |
| M7 initial candidates (analyse step) | 36 | 41 | 81 | 91 | 3.9 |
| M5 top 3 | 35 | 39 | 57 | 74 | 3.0 |
| M5 top 5 | 39 | 43 | 69 | 84 | 5.0 |
| Q27 top 3 + M5 top 3 | 37 | 41 | 78 | 92 | 4.6 |
| **M7 initial + M5 top 3** | **40** | **43** | **89** | **97** | **5.4** |
| M7 initial + Q27 top 3 + M5 top 3 | 40 | 43 | 89 | 98 | 5.7 |
| M7 initial + Q27 top 3 + M5 top 5 | 40 | 43 | 90 | 98 | 6.9 |

Checks against the thesis: Q27 top 3 = 66, M7 top 3 = 69, M7 initial candidates = 81 (all as reported).

## Findings
1. Qwen's final top 3 loses parts it had considered: 81 in the initial candidates, 69 after checking and critique.
2. Qwen's initial candidates and the failure model miss different cases. Together they hold the confirmed part in 89 of 101 held-out cases (88%), with about 5 parts per case.
3. Chosen on development (smallest list with the highest dev coverage, 40/43): **M7 initial candidates + M5 top 3**. Held-out confirms it (89/101).

## What this means
- Coverage is no longer the bottleneck: the ceiling for "right part first after checks" is 88% exact, 96% accepted.
- The 70% first target therefore depends on how well the checks separate about 5 candidates, not on the model.
- No new Qwen run is needed for the shortlist; it can start from the owner's first report (all 101 held-out cases), not only the detailed reports.

## Caveats
- M5's development numbers are optimistic (its parameters were set on those cases); the held-out numbers are the fair ones.
- M7 initial candidates come from one saved run; run-to-run variation (thesis Section 4.3) is not included.
- Coverage is an upper bound for the check loop, not a result.
