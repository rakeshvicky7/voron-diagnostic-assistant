# Waterfall: how much each kind of information adds

Symptom graph (thesis version), held-out cases. Step 2 uses simulated logs (optimistic: the virtual printer shares the graph's knowledge).
Steps 3-4 use a simulated technician who knows only the observable facts of the real forum thread. Steps 5-6 are an upper bound (perfect answers).

### All held-out cases (101 cases)

| Step | Right first | Within 2 checks | Top 3 |
|---|---|---|---|
| 1 one-shot | 54/101 (53 %) | 71/101 (70 %) | 75/101 (74 %) |
| 2 + log | 57/101 (56 %) | 69/101 (68 %) | 74/101 (73 %) |
| 3 + realistic Q&A (n=86) | 46/86 (53 %) | 59/86 (69 %) | 63/86 (73 %) |
| 4 + log + realistic Q&A (n=86) | 48/86 (56 %) | 58/86 (67 %) | 63/86 (73 %) |
| 5 + ideal Q&A | 66/101 (65 %) | 78/101 (77 %) | 84/101 (83 %) |
| 6 + log + ideal Q&A | 71/101 (70 %) | 79/101 (78 %) | 85/101 (84 %) |

### Real cases with thread facts (86 cases)

| Step | Right first | Within 2 checks | Top 3 |
|---|---|---|---|
| 1 one-shot | 45/86 (52 %) | 59/86 (69 %) | 63/86 (73 %) |
| 2 + log | 47/86 (55 %) | 58/86 (67 %) | 63/86 (73 %) |
| 3 + realistic Q&A | 46/86 (53 %) | 59/86 (69 %) | 63/86 (73 %) |
| 4 + log + realistic Q&A | 48/86 (56 %) | 58/86 (67 %) | 63/86 (73 %) |
| 5 + ideal Q&A | 56/86 (65 %) | 65/86 (76 %) | 71/86 (83 %) |
| 6 + log + ideal Q&A | 61/86 (71 %) | 68/86 (79 %) | 74/86 (86 %) |

### Faults a machine log can see (electrical, thermal, firmware, host) (56 cases)

| Step | Right first | Within 2 checks | Top 3 |
|---|---|---|---|
| 1 one-shot | 26/56 (46 %) | 39/56 (70 %) | 41/56 (73 %) |
| 2 + log | 29/56 (52 %) | 36/56 (64 %) | 40/56 (71 %) |
| 3 + realistic Q&A (n=48) | 21/48 (44 %) | 32/48 (67 %) | 34/48 (71 %) |
| 4 + log + realistic Q&A (n=48) | 23/48 (48 %) | 30/48 (62 %) | 34/48 (71 %) |
| 5 + ideal Q&A | 33/56 (59 %) | 42/56 (75 %) | 48/56 (86 %) |
| 6 + log + ideal Q&A | 37/56 (66 %) | 42/56 (75 %) | 47/56 (84 %) |

### Faults a log cannot see (mechanical, material, slicer) (45 cases)

| Step | Right first | Within 2 checks | Top 3 |
|---|---|---|---|
| 1 one-shot | 28/45 (62 %) | 32/45 (71 %) | 34/45 (76 %) |
| 2 + log | 28/45 (62 %) | 33/45 (73 %) | 34/45 (76 %) |
| 3 + realistic Q&A (n=38) | 25/38 (66 %) | 27/38 (71 %) | 29/38 (76 %) |
| 4 + log + realistic Q&A (n=38) | 25/38 (66 %) | 28/38 (74 %) | 29/38 (76 %) |
| 5 + ideal Q&A | 33/45 (73 %) | 36/45 (80 %) | 36/45 (80 %) |
| 6 + log + ideal Q&A | 34/45 (76 %) | 37/45 (82 %) | 38/45 (84 %) |

### Per test set (right first, one-shot -> + log -> + ideal Q&A)

| Set | n | One-shot | + log | + ideal Q&A | + log + ideal |
|---|---|---|---|---|---|
| test_B | 30 | 16 | 17 | 18 | 19 |
| test_C | 9 | 6 | 5 | 8 | 6 |
| test_D | 9 | 5 | 5 | 5 | 5 |
| test_E | 7 | 2 | 2 | 4 | 4 |
| test_F | 7 | 5 | 5 | 6 | 6 |
| test_G | 7 | 7 | 7 | 7 | 7 |
| test_H | 32 | 13 | 16 | 18 | 24 |

### The realistic technician (steps 3-4)
The simulated technician knew only the observable facts of each forum thread. Of 256 questions asked, it answered 247
"unknown", 7 "yes" and 2 "no": the threads simply do not contain the answers to the assistant's questions (people describe
what they noticed, not the checks the graph asks for). Steps 3-4 are therefore a lower bound for a real conversation; a
mechanic standing at the printer could answer most questions, which steps 5-6 (ideal answers) bound from above.

### What is still wrong with ALL the information (log + 3 ideal answers): 30 of 101 cases
- 12 are configuration / firmware faults: their symptoms look exactly like hardware faults, so no symptom question
  separates them. A real klippy.log contains the full printer.cfg: comparing it with the stock configuration would test them directly.
- 16 have the right part outside the top 3 even with perfect answers: the graph does not link the described symptoms to
  the true part (missing knowledge, e.g. X-endstop wiring, webcam load on the host, PID tuned with the fan off).
- The rest are close alternatives where 3 questions were not enough.
With this knowledge the ceiling for the first guess is about 70 %; the gap to 80 % is configuration faults and missing knowledge.
