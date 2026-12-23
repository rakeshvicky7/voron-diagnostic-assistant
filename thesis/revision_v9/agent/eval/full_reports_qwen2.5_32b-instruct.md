# Well-explained problems vs first message (86 real held-out cases, model qwen2.5:32b-instruct)

Full report = first message + all observable facts from the thread (no cause, no fix), about 170 words. Time 12 min.

| Method | Input | Right first | Top 3 |
|---|---|---|---|
| Symptom graph alone | first message | 45/86 (52 %) | 63/86 (73 %) |
| Symptom graph alone | full report | 38/86 (44 %) | 68/86 (79 %) |
| Qwen one call (plain model + knowledge pack) | first message | 50/86 (58 %) | 68/86 (79 %) |
| Qwen one call (plain model + knowledge pack) | full report | 49/86 (57 %) | 74/86 (86 %) |
| Graph + one-call boost | first message | 53/86 (62 %) | 68/86 (79 %) |
| Graph + one-call boost | full report | 50/86 (58 %) | 72/86 (84 %) |
