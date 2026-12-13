# Discriminating checks: result (judged 30 Nov 2026, protocol eval/diffcheck/protocol.md, locked before judging)

Judge: ChatGPT (OpenAI), fresh session, full threads, random A/B order (key unblinded after the file was returned;
no check text was altered). 55 real held-out cases outside batch H; 18 rated "insufficient evidence" for both checks
(thread not accessible or cause not confirmed) and excluded from the paired tests, leaving 37.

| Verdict (37 judged cases) | Fixed check (today) | Discriminating check (new) |
|---|---|---|
| yes - discriminating | 5 | 1 |
| relevant but inconclusive | 18 | 12 |
| unsupported | 14 | 24 |

Primary endpoint (discriminating): new 1 vs fixed 5; new only 0, fixed only 4; exact McNemar p = 0.125. Not supported.
Secondary (unsupported): new 24 vs fixed 14; new only 13, fixed only 3; exact McNemar p = 0.021 - the new checks were worse.
Subgroups: when the leading part was correct (23 cases) discriminating 1 vs 5, unsupported 13 vs 4;
when it was wrong (14 cases) discriminating 0 vs 0, unsupported 11 vs 10.

Interpretation: choosing the symptom question that best separates the two leading suspects mostly produced observation
questions ("is the fan not spinning?") that restate or neighbour the reported symptom, whereas the fixed checks are
targeted tests of the suspected part (measure, swap, inspect). Separating suspects by symptoms is not the same as a check
that settles the fault. Limitations: AI-assisted judgement; imperfect blinding (the new checks have a recognisable
yes/no format); held-out rankings had been seen in Study 2. The method stays off; the fixed checks remain.
