# Cards without failure modes (arm CN) – protocol (written before the run, 13 Dec 2026)

**Question.** In Study 1 the component cards (M3, arm C) beat the model without documentation (M1, arm A), 33 against 20 of 58 (exact top-3). The cards contain two kinds of content: documented facts (function, correct values, pin assignments, links, source) and 52 class-level failure modes written during development. How much of the gain comes from the failure modes?

**Arms (run in one session, same settings as Study 1).** Environment (amended 13 Dec 2026, before any run): one Kaggle GPU session (NVIDIA T4) with Ollama, `qwen2.5:7b-instruct` and `nomic-embed-text`; the Ollama version and model digests are saved with the results. Study 1 itself ran on the laptop, so absolute counts may differ from Table 5.2; the comparison is made only within this session. Arm C reuses the Study 1 card embeddings; arm CN's embeddings are computed in the session.
- C – the original component cards (unchanged).
- CN – the same 28 cards with every "Failure mode: … | symptom: … | check: …" line removed. Everything else is identical to C: model (qwen2.5:7b-instruct), prompt, temperature 0, seed 42, tool-call and character budget, retrieval method (BM25 + embeddings), tool description, 28-part answer list.
- A – no documentation (rerun of M1, optional), so all three arms come from the same session.

C and A are rerun rather than taken from the original run because hardware and reruns can change individual answers (a rerun of C gave 47 then 45 accepted before).

**Cases.** All 58 Study 1 faults (30 real, 28 constructed). No case is added, removed or relabelled.

**Endpoints (fixed in advance).**
- Primary: exact top-3 (primary part among the first three), C vs CN, two-sided exact McNemar test, all 58 cases.
- Secondary: the same for real (30) and constructed (28) separately; CN vs A; accepted top-3; exact top-1; number of answers without a valid component id.
- All tests are supplementary and unadjusted; they are not added to the Holm family of Study 1.

**Expected direction (recorded before the run).** C ≥ CN, because the model with cards tended to choose the part whose failure-mode wording matched the symptom (Section 5.3), and the guide-coverage analysis suggests the failure wording helped even where the documents had the fact.

**Interpretation (fixed in advance).**
- C significantly better than CN: the failure modes contribute beyond the documented facts.
- CN close to C and both better than A: the gain comes mainly from the documented facts and their grouping.
- No significant difference: the contribution of the failure modes is not established; with about 15 discordant cases only a split of about 12 to 3 would be significant, so "no difference" does not prove equivalence.
- Results are reported as they are, in Section 5.3 (one paragraph and one table row) and in 9.3 principle 1 and 10.1, whatever the direction.
