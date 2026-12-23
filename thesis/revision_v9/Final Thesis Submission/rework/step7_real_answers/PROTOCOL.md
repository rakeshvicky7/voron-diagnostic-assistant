# Step 7 – check loop with answers from the real thread record (written 22 Dec 2026, BEFORE running)

Question: does the check loop of step 5 still help when the check answers come from what owners actually reported later in the
thread, instead of being simulated from the confirmed fault?

Cases: held-out cases with extracted thread facts (agent/eval/thread_facts/all_facts.json; the final fix is excluded).
Design of the loop: unchanged from step 5 (shortlist Qwen3.5 27B candidates + failure-model top 3; prior 'mix'; checks chosen by
information gain per effort, without the label; update confidences 0.9 / 0.7).
Answer source (label-blind): the failure model's own symptom reader (engine.link) applied to the joined thread facts.
  yes = the asked symptom is recognised as present; no = recognised as negated; unknown = not mentioned.
Primary rule R1: up to 3 checks are asked; an unknown answer gives no update.
Secondary rule R2: checks are asked until 3 are answered or 6 have been asked.
Control C1: no check selection; the ranking is updated with every symptom recognised anywhere in the facts (passive use of the record).
Comparisons on the same cases: first report only (M7 three-step), step-5 loop with simulated answers, R1, R2, C1.
Primary outcome: exact first rank vs M7, exact McNemar. Secondary: top 3, accepted first, answered checks per case.
Known limits fixed now: the symptom reader misses wordings and can misread; facts were paraphrased with AI help; four cases were
flagged earlier because a later fact comes close to naming the cause.
