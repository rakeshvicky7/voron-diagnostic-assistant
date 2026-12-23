# held  (fmea=fmea_prusa, dev=9, held=21, parts=31, modes=69, symptoms=144)
design: prior=rank, beta=0.0, checks=3
Baseline LLM final top 3 (no checks): first 0/21, top3 0/21
| Scenario | Held first | Held top 3 | Held accepted first | readings/case |
|---|---|---|---|---|
| Reliable answers, read once | 17.0/21 | 19.0 | 21.0 | 2.9 |
| 10% reading error, read once | 14.6/21 | 19.0 | 19.0 | 2.9 |
| 10% reading error, read twice (+third) | 16.3/21 | 19.0 | 20.5 | 6.4 |
| 20% reading error, read twice (+third) | 14.5/21 | 19.0 | 19.0 | 6.8 |
| Symptom shows only sometimes, 10% error, read twice | 14.2/21 | 19.0 | 18.8 | 6.4 |
Paired vs LLM baseline (reliable answers): gained 17, lost 0, exact McNemar p = 1.5e-05
