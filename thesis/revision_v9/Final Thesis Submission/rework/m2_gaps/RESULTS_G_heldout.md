# Graph RAG (arm G) on the 101 held-out cases – candidate lists without a language model (run by RR, 22 Dec 2026)

Script g_heldout_retrieval.py; hybrid search as in the study. Validation: on the 58 Study 1 cases the script reproduced the stored
G run exactly (38 in the seeds, 9 more upstream, 47 reachable).

| Candidate list (held-out, 101) | Confirmed component in the list | Parts per case |
|---|---|---|
| 5 seed cards (search) | 60 | 5 |
| + 3 upstream candidates (graph walk) = graph RAG | 83 (+23) | 8 |
| Qwen3.5 27B analysis-step candidates | 81 | ~3.9 |
| Failure model top 3 | 57 | 3 |
| Final-experiment shortlist (Qwen + failure model) | 89 | 5.4 |
| + graph upstream candidates | 92 | 7.1 |
| + graph seeds and upstream | 96 | 9.7 |

Parts found only through the graph walk: firmware configuration 9, umbilical wiring 8, six others once each.
Search alone as a ranking (first three seeds): top 3 46, first 23 (Qwen3.5 27B M7: 69 and 36; failure model: 57 and 28).
Four confirmed components (DC wiring 2, bed thermal fuse, mains input) have no card or graph node.

## Findings
1. The graph walk generalises: on new cases it added 23 confirmed components beyond the seed cards (Study 1: 9), mostly shared causes (configuration, umbilical wiring). Graph RAG's 8-part list reached 83 of 101, as many as the larger language model's candidate list (81).
2. On held-out cases the search alone ranks much worse than the larger model (top 3: 46 vs 69), so the larger model adds real value in ranking, unlike the 7B model on Study 1's real reports.
3. Graph knowledge and the language model miss different cases: combined with the final-experiment shortlist, coverage rises from 89 to 92 (upstream only) or 96 (all), at the cost of longer lists (7.1 or 9.7 parts).
4. Implication: propagation knowledge is a cheap way to widen the shortlist in the check loop; testing it must be done on development cases and then on fresh cases, not on these 101 (already used).
