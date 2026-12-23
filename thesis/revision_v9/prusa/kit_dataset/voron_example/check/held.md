# held  (fmea=fmea_voron_reference, dev=43, held=101, parts=31, modes=67, symptoms=106)
design: prior=mix, beta=0.0, checks=3
Baseline LLM final top 3 (no checks): first 36/101, top3 69/101
| Scenario | Held first | Held top 3 | Held accepted first | readings/case |
|---|---|---|---|---|
| Reliable answers, read once | 61.0/101 | 85.0 | 77.0 | 3.0 |
| 10% reading error, read once | 51.1/101 | 80.6 | 68.2 | 3.0 |
| 10% reading error, read twice (+third) | 58.5/101 | 83.7 | 74.9 | 6.4 |
| 20% reading error, read twice (+third) | 51.7/101 | 81.1 | 67.6 | 6.9 |
| Symptom shows only sometimes, 10% error, read twice | 51.5/101 | 79.5 | 69.3 | 6.5 |
Paired vs LLM baseline (reliable answers): gained 29, lost 4, exact McNemar p = 1.1e-05
