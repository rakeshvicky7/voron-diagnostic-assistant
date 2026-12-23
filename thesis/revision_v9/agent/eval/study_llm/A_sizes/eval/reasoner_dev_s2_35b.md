# Arm R: the model reasons with the whole printer knowledge (dev, 43 cases)

Model: qwen3.5:35b; variant: facts=False, critique=self, think=0; knowledge pack in every call (about 14,000 tokens). The model answered 43/43 cases. Self-critique revised the ranking in 25 cases; it judged the message 'enough' in 3 cases. Total time 48 min.

| Method | Right first | Within 2 checks | Top 3 |
|---|---|---|---|
| Symptom graph alone (thesis) | 28/43 (65 %) | 35/43 (81 %) | 39/43 (91 %) |
| Arm R: model reasoning with full knowledge | 20/43 (47 %) | 32/43 (74 %) | 35/43 (81 %) |
| Symptom graph + R boost | 30/43 (70 %) | 32/43 (74 %) | 38/43 (88 %) |
| Symptom graph + arm G boost (n=28) | 20/28 (71 %) | 23/28 (82 %) | 24/28 (86 %) |
