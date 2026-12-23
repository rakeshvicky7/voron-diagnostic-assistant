# Twin-based diagnosis on real cases (held)

Observations extracted by the language model; twin diagnosis by src/twin/diagnose.py. Rules fixed before the run.

## First message (101 cases)

Observations filled per case: mean 5.7; numbers: mean 0.3.

| Method | Right first | Top 3 |
|---|---|---|
| Symptom graph (words) | 54/101 (53 %) | 74/101 (73 %) |
| Qwen 32B one call (n=86) | 50/86 (58 %) | 68/86 (79 %) |
| Twin diagnosis | 32/101 (32 %) | 56/101 (55 %) |
| Qwen top 3, ordered by the twin (n=86) | 42/86 (49 %) | 68/86 (79 %) |

Twin put 'healthy printer' first (the observations look normal to it) in 0 cases.

## Well-explained report (thread facts) (86 cases)

Observations filled per case: mean 7.9; numbers: mean 1.8.

| Method | Right first | Top 3 |
|---|---|---|
| Symptom graph (words) | 38/86 (44 %) | 68/86 (79 %) |
| Qwen 32B one call | 49/86 (57 %) | 74/86 (86 %) |
| Twin diagnosis | 29/86 (34 %) | 50/86 (58 %) |
| Qwen top 3, ordered by the twin | 46/86 (53 %) | 74/86 (86 %) |

Twin put 'healthy printer' first (the observations look normal to it) in 0 cases.

