# Functional propagation (after Marandi, Hu & Modarres 2025): development-only test, 30 Nov 2026

Switch: F_FP=1 (off by default; default engine unchanged: held-out 54/101 first, 74/101 top 3).
Method: for every supplier in the component graph (power / signal / drive / feed / command edges, optionally
"configures") one propagated failure mode is added, P(symptom | supplier fault) = G x max P(symptom | dependent mode).
Gate: the propagated mode is used only when two observed (non-context) symptoms are explained by different
dependents that do not explain both (two functions failing at once).
Protocol: tuned on the 43 development cases only; it was to be frozen and run once on a new locked batch I only if it
beat the baseline on development. It did not, so no held-out or new cases were run with it.

Development (43): n, right first (lenient), right first (primary), top 3 (lenient), top 3 (primary)
- baseline: 43, 28, 20, 39, 35
- best of 24 settings (configures included, G 0.4, W 0.1): 43, 27, 20, 39, 35
- all other settings lower (down to 17 / 12 right first)

Reason seen in the cases: the reader's false symptom matches (e.g. "bed not heating" read next to "hotend not heating")
look like several functions failing at once, so the controller board's propagated mode wins cases whose cause is a
single part (P01, P12, R08, C02, C03, C12). Upstream reasoning amplifies reading errors; it would need cleaner
symptom extraction or explicit observations of which functions still work.
