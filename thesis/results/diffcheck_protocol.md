# Discriminating checks: prespecified protocol (written before any judging, 30 Nov 2026)

Question: does choosing the check that best separates the two leading suspects (src/fmea/diffcheck.py) give more
discriminating checks than the fixed check of the leading failure mode (the check shown today)?

- Cases: the 55 real held-out cases with a source thread outside the final batch H (test_B real R15-R30 and batches
  C-G). Their rankings were seen in Study 2, but the check method was designed only on development cases, and none of
  these cases' checks had been judged. Batch H is excluded because its fixed checks were already adjudicated.
- Ranking unchanged; both checks are generated from the same first message. Code frozen by sha256 (key file).
- Judge: ChatGPT (OpenAI) in a fresh session, reading the full thread, blind to which check is new (random A/B order,
  seed 20261130; key kept in key_do_not_send.json). The judge also records the confirmed cause.
- Primary endpoint: share of checks judged "yes - discriminating", new vs fixed, paired exact McNemar (two-sided).
- Secondary: share judged "unsupported"; the same on the cases where the leading part is correct (lenient).
- Interpretation fixed in advance: only a significant increase in discriminating checks supports the method; cases
  with "insufficient evidence" or "not confirmed" are reported and excluded from the primary test.
- This is an AI-assisted judgement, not a review by a human expert.
