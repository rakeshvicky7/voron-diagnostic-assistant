# Step 6 – History prior in the check loop (offline) – 21 Dec 2026

Script: `hist.py`; sensitivity: `sensitivity.txt`.
History = how often each part was the confirmed fault in the 43 development cases (smoothed). Held-out never used as history.
Strength (beta) chosen on development with leave-one-out; held-out run once. Loop otherwise as step 5.

## Choice on development (leave-one-out)
| beta | Dev first (43) | Top 3 |
|---|---|---|
| 0 (no history) | 36 | 40 |
| 0.25 | 35 | 40 |
| 0.5 | 33 | 40 |
| 1.0 | 31 | 37 |
Chosen: beta = 0, so the pre-specified held-out result is identical to step 5 (61 first / 84 top 3).

## Sensitivity on held-out (not used for any decision)
| beta | Held first (101) | Top 3 | Accepted first |
|---|---|---|---|
| 0 | 61 | 84 | 77 |
| 0.25 | 57 | 85 | 75 |
| 0.5 | 58 | 82 | 76 |
| 1.0 | 57 | 81 | 77 |

## Finding
A frequency prior from 43 past cases did not help and slightly hurt exact first place.
- Too little history: 43 cases cover 22 of 31 parts; 16 of the 101 held-out faults are parts never seen in it.
- The mix differs: dev's most common fault was umbilical wiring (6/43); held-out's was firmware configuration (17/101).
- The failure model's prior weights were already set on the development cases, so the history adds little new.

Conclusion: with this little history, frequency priors are not a lever; history would need to be much larger and
from the same population of machines (e.g. a workshop's own repair log). This supports stating history as a
condition for future work, not a demonstrated improvement.
