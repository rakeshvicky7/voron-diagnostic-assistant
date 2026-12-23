# Graph RAG candidate lists without a language model (hybrid search as in the study)

## Held-out (101 cases)
- confirmed component among the 5 seed cards: 60
- found only among the 3 upstream candidates: 23
- reachable by graph RAG (seeds or upstream, 8 parts): 83
- for comparison: Qwen3.5 27B analysis candidates 81; failure model top 3 57; union of all three lists 96

## Study 1 (58 cases)
- confirmed component among the 5 seed cards: 38
- found only among the 3 upstream candidates: 9
- reachable by graph RAG (seeds or upstream, 8 parts): 47

Note: 4 held-out confirmed components (DC wiring 2, bed thermal fuse, mains input) have no card or graph node, so they cannot be reached by G.
