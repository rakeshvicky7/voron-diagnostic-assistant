# Step 1: combining saved configurations (no new model runs)

**Data:** the stored first-report rankings of five configurations, for all 144 cases.

| Configuration | Source |
|---|---|
| M5 failure model | Re-run deterministically from the repository code; it reproduces the thesis exactly |
| M7 Qwen3.5 27B, three steps | `R_held_qwen35` (held-out) and `C_repeats` rep1 (development) |
| Qwen3.5 27B, single call | `counterfactual/results_F1.csv` |
| Gemini 3.5 Flash Lite | `gemini_lite/results_G1.csv` |
| Nemotron 3 Ultra | `nemotron_ultra/results_G1.csv` |

**Method:**
- Rules were compared on the 43 development cases first and then on the 101 held-out cases.
- Score: exact first-rank accuracy, with two-sided exact McNemar tests against the best single configuration (Gemini).
- Everything is **exploratory and post hoc**: the rules were designed after all results were known.

## 0. Check against the thesis

| Configuration | Held-out first (thesis) | Held-out top 3 (thesis) | Development first |
|---|---|---|---|
| M5 | 28 (28) | 57 (57) | 20 (20) |
| M7 Qwen3.5 27B, three steps | 36 (36) | 69 (69) | 22 (22) |
| Qwen3.5 27B, single call | 40 (40) | 66 (66) | 21 (21) |
| Gemini | 46 (46) | 67 (not in thesis) | 28 |
| Nemotron | 41 (41) | 78 (78) | 20 |

All values match the thesis.

## 1. How much could combining gain? (oracle)

**Held-out (101 cases):**
- At least one of the five configurations ranked the confirmed part first in **66** cases, against **46** for the best single configuration (Gemini).
- In **35** cases none of them did.
- The confirmed part was in at least one configuration's top three in **90** cases.

**Pairwise oracles (held-out):**

| Pair | Oracle | Only the first right | Only the second right |
|---|---|---|---|
| M5 + Nemotron | 54 | 13 (M5) | 26 (Nemotron) |
| M5 + Gemini | 53 | 7 (M5) | 25 (Gemini) |
| Gemini + Nemotron | 54 | 13 (Gemini) | 8 (Nemotron) |

**Conclusion:** the configurations clearly complement each other, so there is a lot of room in principle. This matches Kim (2026).

## 2. Simple combining rules (exact first)

| Rule | Development (of 43) | Held-out (of 101) | Against Gemini on held-out (rule only / Gemini only, p) |
|---|---|---|---|
| Gemini alone (best single) | 28 | 46 | — |
| Nemotron alone | 20 | 41 | 8/13, p = 0.383 |
| Vote of 5 first choices (tie → Gemini) | 24 | 49 | 5/2, p = 0.453 |
| Vote of 4 LLM first choices | 26 | 46 | 4/4, p = 1.000 |
| Borda (top 3), 5 configurations | 24 | 48 | 6/4, p = 0.754 |
| Borda (top 3), 4 LLMs | 26 | 48 | 5/3, p = 0.727 |
| Named-part rule (M5 if it ranks a named part first, else Gemini) | 28 | 38 | 3/11, p = 0.057 |
| Named-part rule with Nemotron | 20 | 35 | 6/17, p = 0.035 |
| Fusion: M5 probability + Gemini rank (a = 0.5) | 29 | 46 | 0/0 |
| Fusion: M5 probability + Gemini rank (a = 0.3) | 28 | 46 | 0/0 |
| Fusion: M5 probability + Nemotron rank (a = 0.5) | 22 | 43 | 8/11, p = 0.648 |
| Gemini/Nemotron disagreement → the one M5 ranks higher | 26 | 48 | 5/3, p = 0.727 |
| Gemini/Nemotron disagreement → majority of M5, M7, Qwen single call | 24 | 49 | 5/2, p = 0.453 |
| **Gemini top 3 re-ranked by M5** | 25 | **34** | 4/16, **p = 0.012** |
| **Nemotron top 3 re-ranked by M5** | 20 | **35** | 8/19, p = 0.052 |
| **Union of Gemini and Nemotron top 3, re-ranked by M5** | 22 | **35** | 7/18, **p = 0.043** |

**Findings:**
1. **No simple rule clearly beats Gemini alone.**
   - The rule that does best on development (fusion, 29) gives exactly Gemini's held-out result (46).
   - The rules that look slightly better on held-out (votes: 48–49) were worse than Gemini on development, so a fair procedure would not have chosen them. The differences are small (p > 0.4).
2. **Letting the failure model re-rank the language model's shortlist makes things clearly worse** (46 → 34, p = 0.012). The failure model is the weaker source (28 against 46). Deferring to the weaker source loses correct answers.
   - This contradicts step 3 of the design proposed earlier. It is consistent with Kim (2026): an integration must be judged against its stronger component.
3. **The named-part rule also hurts** (38 and 35). The failure model's advantage on "named part" cases does not generalise: naming a part does not mean that part is faulty.
4. **The large oracle gap (66 against 46) is not captured by any simple rule.** Realising it would need a better case-level selector, which these rules are not. This is the same "unrealised complementarity" Kim reports.

## 3. Agreement as a confidence signal (selective prediction)

The number of the other four configurations that agree with Gemini's first choice:

| Others agreeing | Held-out n | Gemini correct | Development n | Gemini correct |
|---|---|---|---|---|
| 0 | 16 | **2 (12%)** | 2 | 1 |
| 1 | 18 | 7 (39%) | 8 | 6 |
| 2 | 22 | 11 (50%) | 8 | 3 |
| 3 | 31 | 18 (58%) | 11 | 7 |
| 4 | 14 | 8 (57%) | 14 | 11 |

**Held-out: no agreement against at least one agreeing:** 2 of 16 against 44 of 85 correct (Fisher exact p = 0.005).

**Rule: answer if at least one other configuration agrees, otherwise flag** (held-out):
- answers 85 cases with 52% accuracy;
- flags 16 cases where Gemini was right only 12% of the time;
- in 12 of those 16, the confirmed part is in some configuration's top three, so a discriminating check could still separate the candidates.

**When three or more agree but are wrong (19 held-out cases):**
- 13 named an accepted alternative;
- 8 are on the thesis's disputed-label list.

So consensus errors are often label ambiguity, not reasoning errors.

**Caution:** on the development set the signal was not clear, because there were few cases with low agreement. The held-out pattern was found after looking at the data. It needs confirmation on new cases.

## 4. What step 1 means

| Expectation | Result |
|---|---|
| Combining the failure model with the LLM improves the first choice | **No.** It hurts when the failure model re-ranks (46 → 34). Simple votes ≈ the best single model |
| The configurations complement each other | **Yes**, strongly: oracle 66 against 46 |
| Agreement shows when the answer is unreliable | **Yes on held-out:** no agreement → 12% correct against 52% (p = 0.005); not clear on development |

**Implications for the assistant design:**
- Use the **strongest language model** (here Gemini) as the main ranker. Do **not** let the current failure model override it.
- Use **agreement between independent configurations** as an uncertainty flag. When agreement is low, don't commit: show the shortlist and ask for a discriminating check (step 2).
- The failure model's role should move from *ranking* to *choosing checks*: it knows which symptoms each failure mode predicts.
- A learned selector might capture more of the oracle gap, but it needs more labelled cases than the 43 development cases. Treat it as future work.
