# Arm R: the model reasons with the whole printer knowledge (dev, 43 cases)

Model: qwen2.5:7b-instruct; knowledge pack in every call (about 14,000 tokens). The model answered 4/43 cases. Self-critique revised the ranking in 0 cases; it judged the message 'enough' in 0 cases. Total time 670 min.

| Method | Right first | Within 2 checks | Top 3 |
|---|---|---|---|
| Symptom graph alone (thesis) | 28/43 (65 %) | 35/43 (81 %) | 39/43 (91 %) |
| Arm R: model reasoning with full knowledge | 2/43 (5 %) | 3/43 (7 %) | 3/43 (7 %) |
| Symptom graph + R boost | 28/43 (65 %) | 35/43 (81 %) | 38/43 (88 %) |
| Symptom graph + arm G boost (n=28) | 20/28 (71 %) | 23/28 (82 %) | 24/28 (86 %) |
