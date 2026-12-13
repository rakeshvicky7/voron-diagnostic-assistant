# Study of the reasoning model's behaviour (arm R) - protocol, written before the runs (1 Dec 2026)

Question: what drives the language model's diagnostic behaviour in this context - the model (size, generation), the
prompt, the knowledge it is given, the surrounding machine data (logs, earlier cases), or chance (run-to-run variation)?

Fixed in every run unless the factor itself is varied: arm R (tools/test_reasoner.py), Qwen3.5 27B through Ollama on
Kaggle 2x T4, thinking off, temperature 0, seed 42, full knowledge pack, thesis prompts (analyse -> check -> self-critique).
Scores: right first (primary or accepted), strict right first (primary only), top 3. Paired exact McNemar against the
reference run of the same cases; run-to-run variation (S1) is the yardstick for "no real difference".

| Study | Factor | Cases | Runs |
|---|---|---|---|
| S1 | Run-to-run variation | 43 development | 2 repeats of the reference (independent cache tag) |
| S2 | Model size within one family | 43 development | Qwen3.5 9B, Qwen3.5 35B-A3B (reference 27B exists); Qwen 2.5 7B/32B exist |
| S3 | Prompt | 43 development | one plain call ("answer using the documentation"); evidence labels (stated/derived/assumed) added to the thesis prompts |
| S4 | Knowledge in context | 43 development | no knowledge pack (answer vocabulary only) |
| S5 | Machine log | 101 held-out | simulated klippy.log of the faulty printer appended to the message |
| S6 | Historical cases | 101 held-out | 3 most similar solved cases (TF-IDF, never the tested case) appended to the message |

Expectations stated in advance
- S1: first-place answers differ between identical runs in a noticeable share of cases (the loop run reproduced the
  held-out first part in only 19 of 32 cases).
- S2: larger models score higher, with diminishing returns; the 7B model of the older family could not follow the format.
- S3: the plain one-call prompt scores lower than the three-step method; evidence labels change little in right first.
- S4: without the pack R scores lower (seen with Qwen 2.5: 21 vs 18 on development).
- S5: the log helps mainly for faults a log can see (electrical, thermal, firmware); the simulated log is written from the
  true faulty part, so the gain is an optimistic upper estimate.
- S6: similar solved cases help when a similar earlier case exists; nearest-neighbour case retrieval alone gets the
  primary part right in 30 of 101 held-out cases (computed before the runs).

Rules: nothing is tuned between runs; every run is reported, including runs that fail; development and held-out results are
reported separately; results that differ from the reference by less than the S1 variation are reported as no difference.
