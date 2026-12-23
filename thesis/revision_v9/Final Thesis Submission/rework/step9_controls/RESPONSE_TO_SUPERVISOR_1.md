# Response to the supervisor's first review (22 Dec 2026)

New files: step9_controls/controls.py + RESULTS_controls.md (zero-check and random-check controls), step9_controls/reproduce_findings.py
+ findings_reproduced.md (every "chat analysis" number in FINDINGS_FROM_REVIEW.md, reproduced by script).

## (a) Summary
Accepted, with "61 of 101 (60%)" and "Study 1 covered 30 of the 101 held-out cases".

## Risk 1 – controls (run post hoc, design unchanged)
| Condition (101 held-out, reliable answers) | First | Top 3 | vs M7 first |
|---|---|---|---|
| M7 final ranking (baseline) | 36 | 69 | – |
| Loop, 0 checks (starting ranking only) | 40 | 70 | 13/9, p = 0.52 |
| Loop, 1 / 2 / 3 information-gain checks | 49 / 58 / 61 | 75 / 82 / 84 | 3 checks: 29/4, p = 1.1e-05 |
| Loop, 1 / 2 / 3 random checks (mean of 50) | 44.0 / 47.8 / 51.3 | 72.3 / 75.5 / 78.1 | – |
3 information-gain checks vs 0 checks: 21 gained, 0 lost (p = 9.5e-07); information gain beat random checks in 50 of 50 draws.
Decomposition of 36 -> 61: starting ranking +4 (n.s.), any simulated check +11, choosing by information gain +10.
Caution: random checks also gain because their answers are simulated by the same failure model; part of the +11 is the model agreeing
with itself. Development reference: 0 checks 25/43, 3 checks 36/43, M7 22/43.

## Contradictions
1. **Correct – my error.** Appendix G: the 30 November questions were chosen by expected information gain between the failure model's two
   leading candidates, not by the language model. v8 8.7, 9.1, 9.3 and 10.1 misattribute it. Consequence: the only earlier evaluation of
   information-gain questions found them less discriminating (1 vs 5 of 37, p = 0.125) and more often unsupported (24 vs 14, p = 0.021) than
   the fixed confirming checks, mostly because they repeated the reported symptom; and of 256 such questions asked over 86 real reports, 247
   had no answer in the record. Together with Study 5's real-record result this is counter-evidence for the practical value of the selected
   questions and must be discussed as such: information-gain selection works within the failure model's own expectations (simulated answers);
   whether the selected questions are useful at a real machine is doubtful in the available evidence, and part-level confirming checks
   performed better in the one comparison made. Design principle to be reworded accordingly.
2. Agreed: "61 of 101 (60%)" everywhere.
3. Agreed: "Study 1 covered only 30 of the 101 held-out cases (test_B)".
4. Agreed: report targets for both. Voron: first 60% (target 70%: not met), top 3 83% (target 80%: met). Prusa: 81% and 91% (both met);
   Prusa's language model alone already had 81% in the top 3.
5. Resolved: accepted first 77 = 61 exact + 11 accepted alternatives with the confirmed part on the shortlist + 5 accepted alternatives
   with the confirmed part not on the shortlist (step9 RESULTS_controls.md).
6. Prusa labels: unchecked by RR (decision); stated as such.
7. Agreed wording: "one valid run after one invalid run". The ablation is unaffected because it uses the failure model only (the invalid
   run's language-model outputs were empty) and the design was chosen on the development cases.
8. Agreed: Voron accepted repairs confirmed by another user; Prusa required the topic starter (or support relayed by him). State it.
9. Same definition for both machines (the engine's part-name matcher): Voron 17/101, Prusa 20/32. v8 Table 35's 29/101 uses a broader
   keyword list including mentions of replaced parts; keep it only with that definition.
10. Same measure for both packs: Voron 56,208 characters (about 14,000 tokens at four characters per token), Prusa 59,106 (about 14,800).
    The handoff's 10.6k/12.5k used another count; report characters and this approximation.
11. Resolved: graph RAG losses are R06, C01, C06, C26 (33 + 5 - 4 = 34). Real reports: G 16/30, cards 13/30, M1 9/30; later 16: 8, 5, 5.
12. Agreed: full hybrid values 22/43 and 14/22 (64%); the ideal-retriever estimate becomes about 29 (top 3).
13. Agreed: the 16 AI-made citation codes will be reported as AI-coded unless RR verifies them.
14. The critique-prompt finding is already in v8 7.4 (33 -> 40; 16 of 47 changes to the four components; 7 of the 14 displaced correct
    choices). My recount (35 -> 42, 21) used the check-step ranking with a fallback to analysis candidates; the v8 figures stay, the
    FINDINGS entry is withdrawn as a duplicate.
15–17. Agreed: "found after the literature search"; Kim's "worse than the tool alone" restricted to the Tennessee Eastman data (in all five
    datasets conflicting advice overturned correct judgements); the claim "15 papers read in full" is withdrawn (two in full, the others
    abstract, results and conclusion).

## v8 errors added to the register
TOC/list entries with stray text (rebuild), abstract length (check the handbook's 200-word guidance), M6 also in Tables 6 and 7, graph names
(failure-propagation graph vs connection graph; v9 Ch. 3 already separates them), 10.3 still proposing the forum-record test (now done).

## Other risks
2. Provenance stated beside the claim: 45 of 67 failure modes supported by their cited source, 11 by other evidence, the rest engineering
   reasoning; probabilities are AI-assisted estimates.
3. AI involvement and drafting: RR must obtain IU's AI guideline and clear the drafting role with Dr. Mushyam; Appendix F to list the
   analyses, drafting and this AI review. Recommendation: RR rewrites drafted passages in his own words.
4. Traceability: both new scripts archived. Graph RAG omission: reason to be given by RR.
5. Chapter 3: v9 draft is about 18–19 pages; further moves to Appendix C (label checks) and Chapter 4 to 2 pages.
