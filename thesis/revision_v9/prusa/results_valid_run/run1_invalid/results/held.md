# held  (fmea=fmea_prusa, dev=9, held=32, parts=31, modes=69, symptoms=144)
design: prior=rank, beta=0.0, checks=3
Baseline LLM final top 3 (no checks): first 0/32, top3 0/32
| Scenario | Held first | Held top 3 | Held accepted first | readings/case |
|---|---|---|---|---|
| Reliable answers, read once | 17.0/32 | 20.0 | 19.0 | 2.9 |
| 10% reading error, read once | 15.0/32 | 20.0 | 16.7 | 2.9 |
| 10% reading error, read twice (+third) | 16.4/32 | 20.0 | 18.3 | 6.3 |
| 20% reading error, read twice (+third) | 15.2/32 | 20.0 | 16.9 | 6.7 |
| Symptom shows only sometimes, 10% error, read twice | 14.8/32 | 20.0 | 16.4 | 6.4 |
Paired vs LLM baseline (reliable answers): gained 17, lost 0, exact McNemar p = 1.5e-05
