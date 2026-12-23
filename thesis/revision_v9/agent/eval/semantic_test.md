# Meaning-based symptom matching: experiment

Run: 2026-11-20 17:08. No language model. Embedding model: nomic-embed-text.

## 1. Development cases (practice + test_A)

| Version | Cases | Right first | Top 3 | No symptom found |
|---|---|---|---|---|
| words only | 43 | 65 % | 91 % | 1 |
| words + meaning, threshold 0.66 | 43 | 63 % | 88 % | 0 |
| words + meaning, threshold 0.7 | 43 | 63 % | 88 % | 0 |
| words + meaning, threshold 0.74 | 43 | 65 % | 88 % | 0 |
| words + meaning, threshold 0.78 | 43 | 65 % | 91 % | 0 |
| words + meaning, threshold 0.82 | 43 | 65 % | 91 % | 1 |

Best threshold on the development cases: **0.78** (chosen before looking at the held-out cases).

## 2. Held-out cases (run once)

| Version | Cases | Right first | Top 3 | No symptom found |
|---|---|---|---|---|
| words only | 69 | 59 % | 80 % | 6 |
| words + meaning (t = 0.78) | 69 | 59 % | 80 % | 6 |

## 3. Plain-language probes

| Prompt | Words only | Words + meaning |
|---|---|---|
| The plastic quits coming out midway and there is a tapping noise near the motor on top | no_extrusion → extruder_motor | no_extrusion → extruder_motor |
| the hot end keeps getting colder and hotter by itself | - → (follow-up question) | - → (follow-up question) |
| the machine just dies in the middle of a job | - → (follow-up question) | - → (follow-up question) |
| the first layer is good at the front but bad at the back | - → (follow-up question) | fl_one_side → bed_plate_carrier |
| my prints have strings everywhere like a spider web | - → (follow-up question) | - → (follow-up question) |
