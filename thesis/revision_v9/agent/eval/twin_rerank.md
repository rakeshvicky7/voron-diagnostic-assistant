# Analysis-by-synthesis: Qwen 32B proposes, the virtual printer decides

86 real held-out cases. Candidates: Qwen 2.5 32B top 3 (one call, knowledge pack). Rule fixed in advance (see tools/twin_rerank.py).

| Input | Qwen 32B right first | Qwen + twin right first | Top 3 (same candidates) | Re-ordered | Twin moved right part up / down |
|---|---|---|---|---|---|
| First message | 50/86 | 47/86 | 68/86 | 16 | 2 / 5 |
| Well-explained report | 49/86 | 42/86 | 74/86 | 16 | 1 / 8 |
