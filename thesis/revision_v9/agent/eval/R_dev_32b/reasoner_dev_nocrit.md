# Arm R: the model reasons with the whole printer knowledge (dev, 43 cases)

Model: qwen2.5:32b-instruct; variant: facts=False, critique=none, think=default; knowledge pack in every call (about 14,000 tokens). The model answered 43/43 cases. Self-critique revised the ranking in 0 cases; it judged the message 'enough' in 0 cases. Total time 0 min.

| Method | Right first | Within 2 checks | Top 3 |
|---|---|---|---|
| Symptom graph alone (thesis) | 28/43 (65 %) | 35/43 (81 %) | 39/43 (91 %) |
| Arm R: model reasoning with full knowledge | 26/43 (60 %) | 34/43 (79 %) | 37/43 (86 %) |
| Symptom graph + R boost | 30/43 (70 %) | 35/43 (81 %) | 39/43 (91 %) |
| Symptom graph + arm G boost (n=28) | 20/28 (71 %) | 23/28 (82 %) | 24/28 (86 %) |
