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
- Model and settings: Qwen3.5 27B, temperature 0, seed 42, context 24576, thinking model default, runtime Ollama on Kaggle, GPU T4 x2, model tag qwen3.5:27b.
- Output used: step-1 candidates (shortlist) and step-3 final top 3 (baseline).

## Design (fixed on dev by `checkloop.py dev`, copied from results/design.json)
- Shortlist: LLM step-1 candidates + failure-model top 3.
- Prior: rank ; history strength beta: 0.0 ; checks per case: 3 ; no early stop.

## Primary outcome and analysis (held-out, run once)
- Primary: exact first, "reliable answers, read once" vs LLM baseline, exact McNemar, two-sided, alpha 0.05.
- Secondary: top 3; accepted first; scenarios with 10%/20% reading error and double reading.
- Targets stated in advance: top 3 > 80%, exact first > 70%. Reported whatever the outcome.
- Simulated answers come from the failure model -> results are an upper bound.
- With 21 held-out cases, a McNemar test needs at least 6 discordant pairs all in one direction to reach p < 0.05; a non-significant result is likely and must be reported as such.

## Locked files (sha256)
| File | sha256 |
|---|---|
| cases.json | e5800ff0e2564cfe5acaa6574926c63150a69f6f2c0861d953c7ff43df1b489a |
| shortlists.json | 3655be9f58a9ea0203e95fce52a2f1292a08bf3d6bf0af9ab7385a45e29c6d1f |
| fmea_prusa/kb_modes.py | f63ebcea79f41f760205a7aaf6638ecf12ff7659af5090aace11cdc82b4e8469 |
| fmea_prusa/kb_symptoms.py | 8133381e8d12313066dbc6f908da488bc139ed59876b9be71e0f3aef5c84de82 |
| fmea_prusa/engine.py | 5416aead216f8509e512b537de1c5b31f49e059024dea020f640a5abfdc9e464 |
| checkloop.py | 000ed84c86e044fd40bc4c92ac711f8a075def5d3d3d66ee5965f80f140dc9d2 |
| results/design.json | f612c9a1d9c1514cdcb2902490ef571fe41a719ddbfd23a701c9ec231ac9c3b5 |
| pack.txt | e7f0f13fbaa959a697947490846951f4062dcf02943e28dc8d75ba8e0da53a96 |

Locked on 2026-12-21 (before the held-out run).
