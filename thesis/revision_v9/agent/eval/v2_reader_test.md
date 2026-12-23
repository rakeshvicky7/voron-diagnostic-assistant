# Reader v2 and shared-upstream rule: experiment (22 Nov 2026)

Both are OFF by default (F_V2=0, F_UP=0); the thesis numbers are unchanged (held-out 41/69 first, 54/69 top 3).
Run without the language model (STUB=1, PYTHONHASHSEED=0).

## Reader v2 (F_V2=1): seven machine-independent fixes
stemmer doubled consonants (stopped -> stop); typo fixer only for swapped / missing / extra letters (not 'strong' -> 'string');
negation words never count as evidence; all negations read as 'not'; matched words must stand within len(phrase)+3 words;
'not' between the matched words negates; repeated-word wordings ('worse and worse') are not one-word wordings.

| Set | v1 first / top 3 | v2 first / top 3 |
|---|---|---|
| development (43) | 28 / 39 | 29 / 39 |
| held-out (69) | 41 / 54 | 39 / 53 |
| held-out with arm G (30) | 20 / 27 | 18 / 27 |

Note: a first version of v2 (one-letter words like 'x' ignored) was also run on the held-out cases before the fixes were final,
so the held-out result above is not fully independent.

## Shared upstream cause (F_UP): component graph edges (drives, powers, carries_power_to, configures, ...)
A supplier part gets w x (sum of its dependents' scores except the strongest) when two or more dependents are suspected.

| w (chosen on development cases) | dev first / top 3 | held-out first / top 3 |
|---|---|---|
| 0 (thesis) | 28 / 39 | 41 / 54 |
| 0.1 (best on dev) | 29 / 39 | 42 / 55 |
| 0.25 | 29 / 38 | - |
| 0.5 | 24 / 36 | - |

Conclusion: neither change is a meaningful improvement (1-2 cases, within noise). The remaining errors are knowledge-level.
