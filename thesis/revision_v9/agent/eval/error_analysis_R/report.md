# Step 0: Where and why arm R goes wrong

Data: arm R (Qwen 2.5 32B), held-out 101 cases, no-pack run (the only run whose step-by-step answers were saved; its score, 57 right first, is close to the pack run's 56). Source trace: eval/trace_funnel_held_nopack.csv.
Analysis only: nothing is tuned on these cases. Any fix is developed on the 43 development cases and tested on a NEW locked batch.

## 1. The funnel (where the right part is lost)

| Stage | Right part | Lost here |
|---|---|---|
| Among R's candidates (step 1) | 84/101 | 17 never considered |
| First after the check (step 2) | 56/101 | 28 ranked too low |
| First after self-critique (final) | 57/101 | critique: fixed 12, broke 11 |
| In final top 3 | 85/101 | |

R nearly always finds the right part (84 %) but fails to put it first.

## 2. Why (44 cases not right first, one main cause each)

| Cause | Cases | What happens | Matching method |
|---|---|---|---|
| Reasoning | 11 | Enough information, wrong conclusion. Typical: misses a shared component (fans + temperature cut out together = toolhead cable), misreads a Klipper message, ignores what the user saw (user hears the belt skip, model says motor) | Graph/tool verification; self-consistency |
| Self-critique | 11 | Right part was first, the critique moved it down | Replace self-critique with an external check (Huang et al., 2024) |
| Missing information | 10 | Two or more parts fit the message equally; only a question or a check can decide | Information-gain questioning loop (UoT, AMIE, MedKGI) |
| Extraction | 6 | Model marked the correct part as "already replaced" although the user did not replace it (14 such cases in total) | Fact list first, each fact with a quote checked against the message |
| Label debatable | 5 | Expected answer is questionable from the message | Not a model error; report |
| Knowledge | 1 | Pack maps the fault to a different part than the model expects | Fix the knowledge pack wording |

Rater: one AI rater (Claude), from the model's written steps and the case text. Indicative, not a validated coding.

## 3. What this means

- About 28 of 44 errors (reasoning 11 + critique 11 + extraction 6) happen although the message holds enough information. These are fixable by better reasoning control, without new data.
- 10 errors need more information: the questioning loop is the only fix for these.
- R judged the message "enough" in 0 of 101 cases, so it already knows it needs more; it just has no way to ask.
- The self-critique is a coin flip (12 fixed, 11 broke), as the literature predicts for self-correction without outside feedback.

## 4. Proposed order of fixes (develop on the 43 development cases)

1. Facts first with checked quotes (extraction; also reduces anchoring).
2. External check instead of self-critique: the graph scores R's top candidates against the extracted facts; disagreement triggers a second look, not the model's own opinion.
3. Self-consistency: several R runs, vote.
4. Questioning loop: R asks the question that best separates its top 2-3 candidates; answers come from a simulated user that knows only the forum-thread facts.

Upper bound if each fix worked perfectly (not a prediction): critique +11, extraction +6, questioning +10.
