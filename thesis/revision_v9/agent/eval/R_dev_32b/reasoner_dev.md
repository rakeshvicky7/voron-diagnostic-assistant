# Arm R: the model reasons with the whole printer knowledge (dev, 43 cases)

Model: qwen2.5:32b-instruct; knowledge pack in every call (about 14,000 tokens). The model answered 43/43 cases. Self-critique revised the ranking in 42 cases; it judged the message 'enough' in 0 cases. Total time 146 min.

| Method | Right first | Within 2 checks | Top 3 |
|---|---|---|---|
| Symptom graph alone (thesis) | 28/43 (65 %) | 35/43 (81 %) | 39/43 (91 %) |
| Arm R: model reasoning with full knowledge | 21/43 (49 %) | 33/43 (77 %) | 38/43 (88 %) |
| Symptom graph + R boost | 31/43 (72 %) | 35/43 (81 %) | 39/43 (91 %) |
| Symptom graph + arm G boost (n=28) | 20/28 (71 %) | 23/28 (82 %) | 24/28 (86 %) |
