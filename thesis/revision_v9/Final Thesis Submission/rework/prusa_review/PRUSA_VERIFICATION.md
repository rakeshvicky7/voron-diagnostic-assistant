# Independent check of the Prusa replication (22 Dec 2026)

Inputs: Prusa_experiment_handoff.md, prusa_v2_results.zip, prusa_kit_v2_dataset.zip, the two Kaggle notebooks.

## Verified
- All 8 locked files match the SHA-256 values in the protocol (cases, shortlists, failure model x3, check-loop code, design, pack);
  failure model and pack also match the freeze taken before the new cases were collected (21 Dec 17:35 UTC).
- LLM outputs are complete: 120 cached answers, none empty; 41 shortlists, none empty (the run-1 failure is not repeated).
- The held-out result reproduces exactly offline with the delivered kit: LLM alone 10/32 first, 26/32 top 3; check loop 26/32 first,
  29 top 3, 27 accepted first; 16 gained / 0 lost, p = 3.1e-05; same error scenarios; same diagnosis of the 6 misses.
- Contamination check is reasonable: failure model alone has the confirmed part in its top 3 for 20/32 (62%), close to Voron (56%),
  unlike the contaminated pilot (19/21).
- Every label has a documented basis (who confirmed what in the thread) and a URL; exclusions are listed with reasons.

## Robustness (new, not used for any decision)
| Variant | Check loop first | vs LLM alone |
|---|---|---|
| As locked (prior = rank) | 26/32 | 16 / 0, p = 3.1e-05 |
| Voron's design (prior = mix) | 25/32 | 15 / 0, p = 6.1e-05 |
| Failure-model prior only (m5) | 16/32 | 10 / 4, p = 0.18 |
| High-evidence labels only (H, n = 18) | 16/18 (LLM 5/18) | 11 / 0, p = 0.001 |
| Reports that do not name the confirmed part (n = 12) | 8/12 (LLM 2/12) | 6 / 0, p = 0.03 |
The result holds with Voron's design, on the strongest labels, and on reports that do not name the part. It depends on using the
language model's order as the starting weight (m5-only prior: 16/32).

## Points to state or fix
1. **Independence (main limitation).** The same AI assistant wrote the failure model and then collected, paraphrased and labelled the cases.
   Cases were unseen at freeze, but paraphrases were written by someone who knew the model's wording.
2. **Prusa reports are "easier" in one respect:** 20 of 32 reports name the confirmed part (Voron held-out: 17 of 101), mostly because
   Prusa's self-tests and error screens name the part (loadcell test, fan test, display, firmware). The failure model links a recognised
   symptom to the confirmed part in 23/32 (Voron held-out 61/101). This plausibly explains part of the higher level (81% vs 60%).
3. **Labels not yet checked by RR** (the protocol asks for it). Weakest labels: PN005 and PN009 (replacement pending, outcome not reported),
   PN029 ("helped a lot"), PN001 (poster not visible).
4. **Design chosen on 9 dev cases** (rank 8/9 vs mix 8/9 after 3 checks; chosen by fewer checks); both give nearly the same held-out result.
5. Small sample (32), two invalid runs disclosed, same model family: all already in the handoff's limits.

## Safe claim for the thesis
On a second printer family, with a failure model built only from the manufacturer's documentation and 32 cases collected after it was
frozen, the check loop again beat the language model alone (26 vs 10 of 32 right first; 16 gained, 0 lost), also on high-evidence labels
and on reports that do not name the part. The absolute level (81%) is an upper bound and is likely inflated by reports that name the
part and by the non-independent case preparation.
