# How to run the label audit (for RR)

Files in this folder:
- `protocol.md` – the plan, written before judging. Do not change it after you send Step 1.
- `label_audit_step1_blind.xlsx` – send to the engineer first.
- `label_audit_step2_labels_SEND_LATER.xlsx` – send ONLY after Step 1 comes back.
- `sample_key_do_not_send.csv` – which cases are misses/hits. Never send it, and don't tell the engineer.

Steps:
1. Ask the engineer if he can spend about 3 hours (Step 1 about 2–2.5 h, Step 2 about 30 min). Say it is the same kind of task as last time, with 30 new cases.
2. Send `label_audit_step1_blind.xlsx` only. Short message: "Please fill the yellow columns from the forum threads. Don't search for my labels. Send it back when done, then I'll send part 2."
3. When Step 1 comes back, save it here as `label_audit_step1_RETURNED.xlsx`. Do not edit it.
4. Send `label_audit_step2_labels_SEND_LATER.xlsx`. Save the answer here as `label_audit_step2_RETURNED.xlsx`.
5. Tell Claude "label audit returned". Claude computes agreement, kappa and the misses-vs-hits comparison and adds a short paragraph to Sections 3.4.2 and 9.4, plus a sensitivity line.

Do not answer the engineer's questions about what the "right" answer is while he works on Step 1. If he asks about a part name, point him to the 'Parts' sheet.
