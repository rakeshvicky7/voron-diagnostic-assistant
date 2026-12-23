# Test batch H (32 new real cases, locked 26 Nov 2026): one run

Symptom graph only (no language model). 'Rules' = rule A (configuration more likely after 'since build' / 'after a config change', factor 2) + rule B (shared supplier, weight 0.1), frozen on the development cases before this run.

| Version | Right first | Within 2 checks | Top 3 |
|---|---|---|---|
| Symptom graph (thesis version) | 13/32 (41 %, 95 % 26-58) | 19/32 (59 %, 95 % 42-74) | 20/32 (62 %, 95 % 45-77) |
| Symptom graph + knowledge rules | 13/32 (41 %, 95 % 26-58) | 19/32 (59 %, 95 % 42-74) | 21/32 (66 %, 95 % 48-80) |

Rules vs thesis version, right first: rules right where thesis wrong 0, the reverse 0, exact McNemar p = 1.000

Rules vs thesis version, top 3: rules right where thesis wrong 1, the reverse 0, exact McNemar p = 1.000
