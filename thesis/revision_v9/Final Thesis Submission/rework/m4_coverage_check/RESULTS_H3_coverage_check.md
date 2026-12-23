# H3 guide-coverage coding – blind re-coding by RR (22 Dec 2026)

Sample: 15 of the 58 Study 1 faults, 5 per original group (seed 20261222), shown without the original codes; RR coded each as
Fully / Partly / Not covered by the generic guide. Original codes: AI-assisted, before Study 1 (key_DO_NOT_OPEN.json).

| Original \ RR | Fully | Partly | Not |
|---|---|---|---|
| Fully (5) | 4 | 1 | 0 |
| Partly (5) | 1 | 3 | 1 |
| Not (5) | 2 | 0 | 3 |

Agreement 10 of 15; Cohen's kappa 0.50 (linearly weighted 0.49): moderate. Covered (fully or partly) vs not covered: 12 of 15.
The two largest disagreements (R17, R10: original Not, RR Fully) concern faults whose symptom resembles a guide topic
(heating, first-layer defects) but whose cause (heater-cable short; X-rail preload) the guide does not name. The codes were not
changed after the comparison.

Interpretation: the boundary between "fully" and "partly" covered, and between covering a symptom and covering its cause, is
not reliably drawn by either coder. H3 was not supported in the thesis; this check adds that the subgroups it rests on are only
moderately reliable, so the subgroup result should not be read as evidence against H3 either.

Suggested thesis sentence (Section 3.4.2 or 9.4):
A blind re-coding of 15 of the 58 faults by the author, five from each coverage group, agreed with the original AI-assisted
coding in 10 cases (Cohen's kappa = 0.50); disagreements arose mainly where the guide described the symptom but not the cause.
The H3 subgroups therefore rest on a moderately reliable classification.
