# held  (fmea=fmea_prusa, dev=9, held=32, parts=31, modes=69, symptoms=144)
design: prior=rank, beta=0.0, checks=3
Baseline LLM final top 3 (no checks): first 10/32, top3 26/32
| Scenario | Held first | Held top 3 | Held accepted first | readings/case |
|---|---|---|---|---|
| Reliable answers, read once | 26.0/32 | 29.0 | 27.0 | 2.9 |
| 10% reading error, read once | 21.9/32 | 28.5 | 23.1 | 2.9 |
| 10% reading error, read twice (+third) | 24.6/32 | 28.9 | 25.6 | 6.4 |
| 20% reading error, read twice (+third) | 21.5/32 | 28.3 | 22.7 | 6.8 |
| Symptom shows only sometimes, 10% error, read twice | 20.0/32 | 28.4 | 21.2 | 6.5 |
Paired vs LLM baseline (reliable answers): gained 16, lost 0, exact McNemar p = 3.1e-05
