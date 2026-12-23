# Step 3: verification before changing the diagnosis (offline, idealised)

**Setting (as in step 2):**
- **Cases:** Nemotron's 43 remaining misses.
- **Candidates:** Nemotron's top 3.
- **Checks:** chosen by the failure model without knowing the cause.
- **Answers:** simulated from the confirmed part.

**Two scenarios:**
- **Truthful:** every reading is correct.
- **Misleading:** the **first** reading is wrong (yes/no flipped), as if the technician misread or mismeasured once. Later readings are correct.

**What is counted:**
- the number of cases where the confirmed part is ranked first at the end;
- the average number of readings the technician must take.

## Results (43 cases)

| Rule | Truthful: right first | Readings (mean) | Misleading first reading: right first | Readings (mean) |
|---|---|---|---|---|
| R0: follow one check, no verification | 13 | 1.0 | **1** | 1.0 |
| Verify only if the answer changes the diagnosis: repeat the reading | 13 | 1.4 | 2 | 2.0 |
| Verify only if the answer changes the diagnosis: second, different check | 12 | 1.4 | 1 | 1.5 |
| Repeat only if the answer was unexpected (p < 0.4) | 13 | 1.3 | 3 | 2.3 |
| Always repeat the reading; if the two disagree, drop both and ask another check | 13 | 2.0 | 7 | 3.0 |
| Always two different checks (one reading each) | 16 | 2.0 | 1 | 2.0 |
| Three different checks in sequence (from step 2) | 18 | 3.0 | 7 | 3.0 |
| **Two different checks, each read twice; conflicting readings ignored** | **18** | 3.7 | 7 | 4.0 |
| **Three different checks, each read twice; conflicting readings ignored** | **18** | 4.9 | **13** | 5.7 |

The damage from one wrong reading is the drop from the truthful to the misleading result:

| Rule | Drop |
|---|---|
| No verification | 13 → 1 (12 cases lost) |
| Three checks, each read twice | 18 → 13 (5 cases lost) |

## What this shows
1. **Triggered verification barely helps.** Rules that verify only when the answer would change the diagnosis, or only when it is unexpected, protect almost nothing (1–3 of 43). A wrong reading often *confirms* the model's existing wrong answer, so the trigger never fires. **A wrong result that agrees with what the model already believes is the dangerous one.**
2. **Protection comes from redundancy, not from a clever trigger.**
   - Reading every check twice and ignoring conflicting readings, across three different checks, kept 13 of 43 right despite a wrong first reading, against 1 without verification.
   - It also kept the full benefit when all readings were right (18).
3. **Protection costs effort:** about 5–6 readings instead of 1. That is acceptable for cheap checks (looking, simple tests, the screen), which were most of the selected checks, and too costly for complex measurements.
4. **Different checks are better than one repeated check** for finding the cause (16–18 against 13). Repeated readings are better for catching a single misreading. The best rule combines both.

## Limitations
- **Idealised:** the answers come from the same failure model that chooses and interprets the checks.
- **Only one-off errors were simulated.** A *systematic* error, such as always measuring the wrong way, would survive repeated readings. Only different checks would catch it.
- **The thesis misleading-check experiment was different:** it pointed to a specific wrong part through a language model. Here the misleading reading is a flipped yes/no answer interpreted by the failure model.
- **Exploratory:** designed and evaluated on the same cases.

## Resulting design rule
> Do not change the diagnosis on one observation. Ask two to three different, cheap checks and confirm each reading (repeat it, or check the same condition another way). Ignore readings that contradict each other and ask another check.
