# Protocol – check-loop replication on Prusa MK4 / MK4S / CORE One (fill in and lock BEFORE the held-out run)

Date locked: ____ (filled by lock_protocol.py)  Author: RR

## Data
- Case source: forum.prusa3d.com threads (English forum, MK4 / MK4S / CORE One sections), opening posts 2023-04 to 2026-05, collected 2026-12-21.
- Inclusion rule: (1) the topic starter, or Prusa support as relayed by the topic starter, names the cause or the part that was replaced/adjusted;
  (2) that part is one of the 31 parts; (3) one machine, one fault; (4) the opening post describes the fault without stating the cause or the repair.
  Excluded (rule, not result): no resolution; whole hotend replaced (cause not specific); fix reported only by another user; not a printer part (router); MMU threads.
- Text used: the owner's FIRST post only, paraphrased in plain English (same practice as the Voron cases). Label: confirmed part (`primary`) and accepted parts (`ok`) from the thread's resolution.
- Split (fixed before any model run, Python random.Random(42).sample of the 30 sorted ids): dev = 9 cases, held-out = 21 cases.
  Dev: PR001, PR004, PR005, PR008, PR009, PR021, PR024, PR025, PR029.
- Evidence level of labels: dev H 6 / MH 2 / M 1; held-out H 12 / MH 4 / M 5.
- Deviation from the kit: 21 held-out cases (kit suggests >= 60). Results are a pilot; confidence intervals will be wide.

## Failure model
- Built from: MK4S handbook 1.01, CORE One handbook 1.01, MK4 kit assembly manual, MK4->MK4S upgrade manual, CORE One kit assembly manual,
  buddy-error-codes.yaml (Prusa-Error-Codes), xBuddy schematic rev 44. Every failure mode carries a source tag (HB4, HB1, MAN4, MANU, MAN1, ERR, SCH, PHY).
- Parts: 31, failure modes: 69, symptoms: 144 (26 measure/test checks), links: 449, wordings: 700.
- Built AFTER the cases were collected (honest statement): the same assistant (Claude) that collected and labelled all 30 threads, including the
  held-out ones, then wrote the failure model. Wordings that echoed specific case texts were removed on purpose (about 100), and the model was written
  from the documents, but knowledge of the cases cannot be ruled out. This favours the failure model and the check loop. See RUN_PRUSA.md section 5.
- Wordings refined on dev only: yes, 2 changes (removed "lubricated the rods" from lubed_fixes and "the test print works" from sample_gcode_ok: both
  matched reports that said the opposite). Before that, wordings were checked only against each other (cross-talk test), not against cases.
- Engine: copy of the Voron engine; only the machine blocks replaced (firmware error regexes instead of Klipper, MENTION, QUALITY, OK_AFTER ids, texts).
  All Appendix D parameters unchanged (leak 0.03/0.12, named-part factor 3, yes/no 0.9/0.7, costs, stop rules).

## Language model
- Model and settings: Qwen3.5 27B, temperature 0, seed 42, context ____ (recommended 24576: the pack is about 12.5k tokens), thinking on/off ____, runtime (Ollama on Kaggle / local) ____.
- Output used: step-1 candidates (shortlist) and step-3 final top 3 (baseline).

## Design (fixed on dev by `checkloop.py dev`, copied from results/design.json)
- Shortlist: LLM step-1 candidates + failure-model top 3.
- Prior: ____ ; history strength beta: ____ ; checks per case: 3 ; no early stop.

## Primary outcome and analysis (held-out, run once)
- Primary: exact first, "reliable answers, read once" vs LLM baseline, exact McNemar, two-sided, alpha 0.05.
- Secondary: top 3; accepted first; scenarios with 10%/20% reading error and double reading.
- Targets stated in advance: top 3 > 80%, exact first > 70%. Reported whatever the outcome.
- Simulated answers come from the failure model -> results are an upper bound.
- With 21 held-out cases, a McNemar test needs at least 6 discordant pairs all in one direction to reach p < 0.05; a non-significant result is likely and must be reported as such.

## Run history (deviation, stated before run 2)
- Run 1 (2026-12-21, Kaggle, T4 x2, thinking = model default) is INVALID: all 30 LLM answers were empty (thinking used the whole token budget),
  so LLM candidates were 0/30 and the baseline 0/21 measures nothing. The McNemar p = 1.5e-05 is not a result. Files kept in run1_invalid/.
- Failure model + checks, no LLM (ablation, upper bound): held first 17/21, top 3 19/21, accepted first 21/21. Not comparable with v2:
  this held-out set is contaminated (failure model alone 19/21 in top 3).
- Fixes for run 2 (plumbing only): thinking off; empty answers are not cached and stop the run.

## Locked files (sha256)
| File | sha256 |
|---|---|
| cases.json | |
| shortlists.json | |
| fmea_prusa/kb_modes.py | |
| fmea_prusa/kb_symptoms.py | |
| fmea_prusa/engine.py | |
| checkloop.py | |
| results/design.json | |
| pack.txt | |
