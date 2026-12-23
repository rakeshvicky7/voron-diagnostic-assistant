# Study of the reasoning model's behaviour (arm R): results (2 Dec 2026)

Reference: Qwen3.5 27B, full knowledge pack, three-step prompt (analyse -> check -> self-critique), thinking off.
Development reference: 29/43 right first (strict 22), top 3 37. Held-out reference: 61/101 (strict 36), top 3 88.
p = exact McNemar against the reference on the same cases.

## S1 Run-to-run variation (43 development cases)
Two independent repeats (fresh model calls, different Kaggle sessions): first-ranked part identical to the reference in
43/43 cases, both runs; all scores identical. With temperature 0 and a fixed seed the setup is reproducible.
Note: the questioning-loop run reproduced the held-out first part in only 19/32 cases. That run differs from the repeats in
an unexplained way (later model downloads contained an extra 13-byte configuration layer); it is reported as an open point,
not as general run-to-run noise.

## S2 Model size (43 development cases, same family, same prompt)
| Model | Active parameters | Right first | Strict first | Top 3 | vs 27B |
|---|---|---|---|---|---|
| Qwen3.5 35B-A3B (mixture of experts) | about 3B | 20 | 16 | 35 | 2 / 11, p = 0.022 |
| Qwen3.5 9B | 9B | 23 | 19 | 37 | 4 / 10, p = 0.18 |
| Qwen3.5 27B (reference) | 27B | 29 | 22 | 37 | - |
| Qwen 2.5 32B (older generation) | 32B | 21 | - | 38 | earlier run |
| Qwen 2.5 7B (older generation) | 7B | answered 4/43 | - | - | earlier run |
Accuracy follows the parameters active per answer, not the nominal size; generation matters as much as size.
The 9B model judged the message 'enough' in 15 cases (27B: 6) - smaller models are more confident.

## S3 Prompt and S4 knowledge (43 development cases, Qwen3.5 27B)
| Variant | Right first | Strict first | Top 3 | vs reference | Time |
|---|---|---|---|---|---|
| Three-step method (reference) | 29 | 22 | 37 | - | 130 min |
| One plain call ("answer using the documentation") | 25 | 21 | 36 | 3 / 7, p = 0.34 | 6 min |
| Three steps + evidence labels (stated / derived / assumed) | 26 | 19 | 36 | 6 / 9, p = 0.61 | 151 min |
| Three steps, no knowledge pack | 23 | 19 | 34 | 1 / 7, p = 0.07 | 71 min |
The knowledge pack matters most; prompt structure matters less; the evidence labels did not help. The plain one-call
prompt reaches most of the accuracy at 1/20 of the time.
graph + R stays at 27-30/43 in every variant: the graph damps the model's variation.

## S5 Machine log (101 held-out cases; simulated klippy.log written from the true faulty part - optimistic)
| | Reference | + log | gained / lost | p |
|---|---|---|---|---|
| R right first | 61 | 68 | 19 / 12 | 0.28 |
| R strict first | 36 | 47 | 22 / 11 | 0.08 |
| R strict top 3 | 69 | 78 | 14 / 5 | 0.064 |
| graph + R right first | 64 | 65 | 5 / 4 | 1.0 |
By fault type (R right first): faults a log can see (56 cases) 34 -> 39; faults a log cannot see (45) 27 -> 29.
'Enough information' judged in 55 cases (reference 34).

## S6 Historical cases (101 held-out; 3 most similar solved cases, never the tested case)
| | Reference | + 3 similar cases | gained / lost | p |
|---|---|---|---|---|
| R right first | 61 | 62 | 15 / 14 | 1.0 |
| R strict first | 36 | 46 | 19 / 9 | 0.087 |
| R strict top 3 | 69 | 77 | 10 / 2 | 0.039 |
| graph + R right first | 64 | 62 | 4 / 6 | 0.75 |
When a retrieved case has the same faulty part (52 cases): 34 -> 40. When none does (49 cases): 27 -> 22.
The model follows the earlier cases: helpful when a matching case exists, misleading when not.

## Reading
1. The model is deterministic in this setup; differences between variants are real effects of the variant.
2. What the model is given matters more than how it is asked: knowledge pack (+6), machine log (+7, strict +11),
   similar cases (strict +10). Prompt wording changes little.
3. Capacity matters as active parameters and model generation.
4. Logs and history move R towards the exact part (strict scores) more than the lenient score shows.
5. History is double-edged: it helps only when a truly similar earlier case exists - a case base must be large and from
   the same machine before it pays off.
