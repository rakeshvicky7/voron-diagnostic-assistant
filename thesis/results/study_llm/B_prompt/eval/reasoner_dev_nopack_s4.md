# Arm R: the model reasons with the whole printer knowledge (dev, 43 cases)

Model: qwen3.5:27b; variant: facts=False, critique=self, think=0; NO knowledge pack (answer vocabulary only: part and failure-mode names). The model answered 43/43 cases. Self-critique revised the ranking in 23 cases; it judged the message 'enough' in 2 cases. Total time 71 min.

| Method | Right first | Within 2 checks | Top 3 |
|---|---|---|---|
| Symptom graph alone (thesis) | 28/43 (65 %) | 35/43 (81 %) | 39/43 (91 %) |
| Arm R: model reasoning with full knowledge | 23/43 (53 %) | 33/43 (77 %) | 34/43 (79 %) |
| Symptom graph + R boost | 27/43 (63 %) | 35/43 (81 %) | 39/43 (91 %) |
| Symptom graph + arm G boost (n=28) | 20/28 (71 %) | 23/28 (82 %) | 24/28 (86 %) |
