# Round-5 analyses from saved outputs (13 Dec 2026, no model runs)

1. Final batch (test_H) without the five labels ChatGPT disputed (H50, H51, H64, H68, H69); exact first, 27 cases (32 before):
   M5 3 (5), M6 5 (6), Qwen2.5 32B three steps 9 (10), Qwen3.5 27B three steps 9 (10), single call 8 (9), + log 11 (12), + cases 11 (13), Gemini 12 (14), Nemotron 11 (13).
   M5's hits among the disputed cases: H50, H68. Source: case_level/load.py, case_ledger.csv.
2. M5 sensitivity under exact scoring: eval/sensitivity_exact.md (tools/sensitivity_exact.py). Held-out exact first: original 28 %, noise ±30 % 27 (24–34), ±50 % 28 (24–34), two levels 32, equal priors 27, structure only 29.
3. H3 post hoc permutation test (Qwen, exact top-3; statistic = weighted between-group variance of paired outcome d ∈ {+1, 0, −1}; 200,000 label permutations, seed 20261213): p = 0.054. Group means: covered +0.70 (7/0 of 10), partly +0.25 (4/0 of 16), not covered +0.25 (10/2 of 32).
4. 177 case–comparison pairs: case_level/breakdown_177.md (18 ordered comparisons; 109 at rank 2, 141 in top 3).
5. Mistral correction turns (format_retry in eval/results_raw_mistral-7b.jsonl, 58 cases): B 54, C 53, D 56.
6. Gemini label check (eval/second_reviewer.md): scored 28 Nov 2026; 100/144 first choice accepted, kappa 0.43 on the primary part.
7. Kaggle repeats used independent cache tags (eval/study_llm/protocol.md, S1).
