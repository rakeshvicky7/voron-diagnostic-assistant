# Step 2: choosing the check without knowing the cause (offline, idealised)

**Question:** can the failure model choose a discriminating check by itself, without knowing the confirmed cause, for the 43 cases Nemotron still got wrong after the detailed report? And how does that compare with the thesis result, where checks written knowing the cause recovered 28 of 43?

## Method (exploratory, designed after all results were known)
1. **Cases:** the 43 remaining misses (`results/check_test/checks.json`). The input is the detailed report: the first report plus the later thread observations.
2. **Candidates:**
   - **A:** Nemotron's top 3;
   - **B:** Nemotron's top 3 + M5's top 3;
   - **C:** Nemotron's + Gemini's + M5's top 3, about 5 parts on average.

   Prior weight 0.5 / 0.3 / 0.2 by Nemotron rank (0.1 for added parts). Within each part, the failure modes are weighted by M5's posterior.
3. **Check choice:** the failure model picks the observable symptom question (look, listen, feel, screen, test, measure) with the highest information gain about the part, per unit of effort. **It does not use the label.**
4. **Answer:** simulated from the **confirmed part's** failure modes, with the same idea as the thesis experiment, "the result expected under the confirmed fault". Yes if P(yes | confirmed part) ≥ 0.5.
5. **Update:** Bayes with the failure model's own likelihoods (answer confidence 0.9 for yes, 0.7 for no). Up to three checks in sequence.
6. **Misleading control:** the first answer is flipped and the next checks are answered truthfully.

**Important limitation:** the answers come from the same failure model that chooses and interprets the checks. This is a best case, which assumes the failure model's symptom links are right and the result is read correctly. It shows whether automatic selection *can* work, not that it *does* work at a real machine or with a real language model.

## Results (43 cases)

| Candidate set | Confirmed part among candidates | Right first after 1 check | after 2 | after 3 |
|---|---|---|---|---|
| A: Nemotron top 3 | 26 | 13 | 16 | **18** |
| B: + M5 top 3 | 30 | 12 | 16 | **20** |
| C: + Gemini + M5 top 3 | 31 | 12 | 18 | **20** |
| A, first answer misleading | 26 | 1 | 1 | 7 |
| B, first answer misleading | 30 | 1 | 1 | 8 |
| C, first answer misleading | 31 | 1 | 1 | 8 |

- **Reference (thesis):** one check written *knowing the cause*, interpreted by Nemotron, recovered **28 of 43**.
- **Within reach:** in set A, the confirmed part was a candidate in 26 cases, and three automatic checks recovered 18 of them (69%).
- **Accepted alternatives:** in set A, an accepted part was first after three checks in 32 of 43 cases.
- **Check types:** the first checks chosen (set A) were mostly cheap: look 15, test 12, screen 8, feel 5, listen 3.
- **Per case:** `step2_cases.md` lists every case, the candidates and the first check chosen.

## What this shows
1. **Automatic check selection is possible in principle.** Without knowing the cause, the failure model recovered **18–20 of 43** after three checks. That is about 65–70% of what fault-informed checks achieved (28).
2. **The main limit is the candidate list, not the checks.** In 13–17 of 43 cases the confirmed part was not among the candidates, so no check could find it. Widening the list from 3 to about 5 parts raised coverage from 26 to 31 but gained little at first place.
3. **One check is not enough; several checks help** (13 → 16 → 18 in set A). Asking in sequence works better than one single check.
4. **Several checks also give some protection against a wrong result.**
   - With a misleading first answer, a single check led to almost nothing (1 of 43).
   - Two more truthful checks recovered part of the damage (7–8).
   - This supports the verification idea: don't decide from one observation.
5. **This is a best-case estimate.** The answers were simulated from the failure model itself. The real test is to give the selected checks with real results to the language model, or to a technician.

## Next
- **Real test:** for each of the 43 cases, take the automatically selected check and have its result written from the thread or the confirmed cause, as in the thesis experiment. Then let Nemotron interpret it. That needs the Nemotron API key (run it on your machine).
- **Step 3 (verification):** test a consistency rule, where the assistant asks a second check when the first answer contradicts the other evidence, against the misleading results.
