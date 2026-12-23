# Step 5 – Check loop on Qwen shortlists, simulated technician (arm B), offline – 21 Dec 2026

Scripts: `step5.py` (design choices on development), `held.py` (held-out, run once), `diag.py` (miss analysis).
Input: owner's first report only. Shortlist: Qwen3.5 27B initial candidates + failure-model top 3 (step 4).
Checks: up to 3, chosen by the failure model by information gain per effort, without the label.
Answers: simulated from the confirmed part with the failure model (what the fault would show).

## Design fixed on development (43 cases) before the held-out run
| Prior | 0 checks | 1 | 2 | 3 |
|---|---|---|---|---|
| failure model only | 20 | 28 | 32 | 35 |
| Qwen order | 24 | 30 | 32 | 34 |
| **mix (chosen)** | 25 | 29 | 31 | **36** |
Early stopping did not help (34–35); no stopping rule used.

## Held-out (101 cases), run once
Baseline, Qwen3.5 27B M7 (three steps, no checks): first 36, top 3 69.

| Scenario | Dev first (43) | Held first | Held top 3 | Held accepted first | readings/case |
|---|---|---|---|---|---|
| Reliable answers, no error, read once | 36.0 | **61.0** | **84.0** | 77.0 | 3.0 |
| 10% reading error, read once | 29.9 | 51.3 | 79.9 | 68.2 | 3.0 |
| 10% reading error, read twice (+third on conflict) | 34.2 | 58.5 | 82.7 | 74.9 | 6.4 |
| 20% reading error, read twice (+third) | 29.6 | 51.7 | 80.2 | 67.4 | 6.9 |
| Fault shows symptom only sometimes, 10% error, read twice | 28.4 | 51.4 | 78.9 | 68.8 | 6.5 |
(Scenarios with error: mean of 50 repetitions.)

Paired, reliable answers vs M7: 29 gained, 4 lost, exact McNemar p = 1.1e-05.

## Against the targets (exact first > 70%, top 3 > 80%)
- Top 3: **met** (84%; 80–83% with reading error and double reading).
- Exact first: **not met** (61% at best; 51–59% with error). Accepted first: 77% (secondary measure).
- Development (84%) overstated held-out (60%): the failure model's parameters were set on development cases.

## Why the 40 held-out misses remain (reliable-answer run)
| Reason | Cases |
|---|---|
| Right part not on shortlist | 12 |
| Leader is an accepted alternative (counted correct under "accepted") | 11 |
| The checks asked could not separate the right part from the leader | 12 |
| Checks separated them, but prior/update still favoured the leader | 5 |

## Caveats
- Upper-bound estimate: the same failure model chooses, simulates and interprets the checks.
- Real-record answers (arm A) are not yet tested and will be lower.
- Any change to the design after this run must be validated on new cases, not on these 101.
