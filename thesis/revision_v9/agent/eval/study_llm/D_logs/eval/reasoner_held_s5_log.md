# Arm R: the model reasons with the whole printer knowledge (held, 101 cases)

Model: qwen3.5:27b; variant: facts=False, critique=self, think=0; knowledge pack in every call (about 14,000 tokens). The model answered 101/101 cases. Self-critique revised the ranking in 76 cases; it judged the message 'enough' in 55 cases. Total time 449 min.

| Method | Right first | Within 2 checks | Top 3 |
|---|---|---|---|
| Symptom graph alone (thesis) | 54/101 (53 %) | 71/101 (70 %) | 75/101 (74 %) |
| Arm R: model reasoning with full knowledge | 68/101 (67 %) | 83/101 (82 %) | 89/101 (88 %) |
| Symptom graph + R boost | 65/101 (64 %) | 78/101 (77 %) | 85/101 (84 %) |
| Symptom graph + arm G boost | 61/101 (60 %) | 77/101 (76 %) | 86/101 (85 %) |
