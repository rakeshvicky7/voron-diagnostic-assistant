# Appendix D: The Failure Model (M5)

**Structure.** The knowledge base houses 31 parts, 67 failure modes, 106 symptoms rendered in 625 wordings, and 348 symptom links. Every failure mode $m$ is assigned to exactly one part and bears a prior weight $w_m$. Every link stipulates $P(s \mid m)$, the probability of symptom $s$ given mode $m$. Normalising the weights inside each part endows all parts with identical prior mass, so that the ranking between parts is driven by the reported symptoms. The prior-only baseline of Section 6.2 departs from this, ordering parts instead by the aggregate of their raw weights.

**Reading the report.** Stemming pares the report down to word roots, trivial typing slips are amended, and each symptom is collated with its wordings. A match furnishes evidence $e_s = +c$ for an affirmed symptom or $-c$ for a negated one ("no clicking", say), with $c \in (0, 1]$ expressing the confidence of the match. Any part the technician names is flagged as mentioned unless the report declares it already replaced.

**Posterior.** With priors normalised inside each part,

$$\pi_m = \frac{w_m}{\sum_{m' \in \text{part}} w_{m'}},$$

the score of mode $m$ is

$$\log S_m = \log \pi_m + \mathbf{1}[\text{part named}]\,\log B + \sum_s \log\left(c_s L_{m,s} + (1 - c_s) \cdot 0.5\right),$$

where $L_{m,s} = P(s \mid m)$ for an observed symptom and $1 - P(s \mid m)$ for a negated one. Symptoms unconnected to $m$ are assigned a leak probability of 0.03, raised to 0.12 for contextual symptoms such as "since the build". The summation presupposes that the symptoms are conditionally independent given the failure mode. This approximation is liable to double-count closely allied symptoms, so the scores amount to model-derived estimates and lay no claim to calibration. Scores are normalised across all modes. A part's probability is the sum over its modes, renormalised across parts.

**Next question.** Should no part hold a clear lead, every symptom tied with P ≥ 0.3 to one of the six likeliest modes qualifies as a candidate question. Its worth is gauged as the expected diminution in the entropy of the part distribution afforded by a yes or no reply, divided by the exertion the observation entails. Replies are admitted with a confidence of 0.9 when affirmative and 0.7 when negative.

Table D.1: Parameters of the thesis version (fixed on the development cases)

| Parameter | Value |
|---|---|
| Leak probability, ordinary symptom | 0.03 |
| Leak probability, context symptom | 0.12 |
| Prior factor for a part named in the report (B) | 3.0 |
| Part score | Sum over its failure modes |
| Confidence of a yes / no answer | 0.9 / 0.7 |
| Effort weights: look, listen, screen / context / feel / test / measure | 1.0 / 0.8 / 1.3 / 1.4 / 2.2 |
| Stop asking when the leading part reaches | 0.75, or 0.55 and three times the second (after at least one question) |
| Maximum questions; minimum information gain | 8; 0.04 bits |
| M6: boost for the language model's first three parts | 5, 3, 2 |
| Optional rules (configuration context, shared supplier, propagated modes) | Off |

Source: Own representation.

