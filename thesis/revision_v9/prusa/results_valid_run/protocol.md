# Protocol v2 – check-loop on Prusa MK4 / MK4S / CORE One, NEW post-freeze test set (fill in and lock BEFORE the held-out run)

Date locked: ____ (filled by lock_protocol.py)  Author: RR

## Why a v2
The first held-out set (21 cases, prusa/) is contaminated: the failure model was written after its author had read all 30 threads.
The failure model alone put the confirmed part in its top 3 for 19/21 of those cases (Voron reference: 57/101). v2 replaces the held-out set
with threads collected only AFTER the failure model was frozen.

## Freeze (checked before and after collection, unchanged)
| File | sha256 at freeze (2026-12-21 17:35 UTC) |
|---|---|
| fmea_prusa/kb_modes.py | f63ebcea79f41f760205a7aaf6638ecf12ff7659af5090aace11cdc82b4e8469 |
| fmea_prusa/kb_symptoms.py | 8133381e8d12313066dbc6f908da488bc139ed59876b9be71e0f3aef5c84de82 |
| fmea_prusa/engine.py | 5416aead216f8509e512b537de1c5b31f49e059024dea020f640a5abfdc9e464 |
| pack.txt | e7f0f13fbaa959a697947490846951f4062dcf02943e28dc8d75ba8e0da53a96 |

## Data
- Dev: the same 9 dev cases as v1 (PR001, PR004, PR005, PR008, PR009, PR021, PR024, PR025, PR029), unchanged. The v1 held-out cases are not used.
- Held-out: 32 new cases PN001-PN032 from forum.prusa3d.com (English forum, MK4 / MK4S / CORE One sections), none of them among the 30 v1 threads.
  Opening posts 2024-07 to 2026-04 (dates not shown on the page for 4 threads). Collected 2026-12-21 after the freeze.
- Inclusion rule (same as v1): (1) the topic starter, or Prusa support as relayed by the topic starter, names the cause or the part that was
  replaced/adjusted; (2) that part is one of the 31 parts; (3) one machine, one fault; (4) the opening post does not state the cause or the repair.
  Exclusions are listed with reasons in new_cases_notes.md (about 45 threads: no resolution, fix only from another user, opening post states the cause,
  other model, MMU, not a printer part). One accepted case was dropped on re-check because the fix came from another user (N11).
- Text: the topic starter's FIRST post only, paraphrased. Labels: `primary` and `ok` from the thread's resolution. Evidence: H 18 / MH 10 / M 4.
- No case was used to change the failure model, the pack or the prompts. All 32 are held-out; there is no new dev case.

## Honest limits
- The same assistant (Claude) wrote the failure model and then collected, paraphrased and labelled these cases. The cases were unseen when the model
  was written, but the paraphrases were written by someone who knew the model. Labels still need RR's check against the threads (column `confirmed`).
- Diagnostic, failure model only (no LLM), computed when the set was built: top 3 contains the confirmed part in 20/32 held-out cases
  (v1 contaminated set: 19/21; Voron: 57/101). This is reported as a contamination check, not as a result of the method.
- 32 held-out cases (kit suggests >= 60). Pilot; wide confidence intervals.

## Failure model
- As in v1 (31 parts, 69 failure modes, 144 symptoms, 449 links, 700 wordings; Appendix D parameters unchanged). Frozen, see table above.

## Language model
- Model and settings: Qwen3.5 27B, temperature 0, seed 42, context 24576, thinking off, runtime Ollama on Kaggle, GPU T4 x2, model tag qwen3.5:27b.
- Output used: step-1 candidates (shortlist) and step-3 final top 3 (baseline).

## Design (fixed on dev by `checkloop.py dev`, copied from results/design.json)
- Shortlist: LLM step-1 candidates + failure-model top 3.
- Prior: rank ; history strength beta: 0.0 ; checks per case: 3 ; no early stop.

## Primary outcome and analysis (held-out, run once)
- Primary: exact first, "reliable answers, read once" vs LLM baseline, exact McNemar, two-sided, alpha 0.05.
- Secondary: top 3; accepted first; scenarios with 10%/20% reading error and double reading.
- Targets stated in advance: top 3 > 80%, exact first > 70%. Reported whatever the outcome.
- Simulated answers come from the failure model -> results are an upper bound.
- With 32 cases a McNemar test still needs at least 6 discordant pairs all in one direction for p < 0.05.

## Run history (deviation, stated before run 2)
- Run 1 (2026-12-21, Kaggle, T4 x2, thinking = model default) is INVALID as a test of the method. Every LLM call returned an empty answer:
  with thinking on, Qwen3.5 used its whole token budget thinking (num_predict 1500/1200/600) and gave no JSON. The script cached the empty
  answers silently, so all 41 shortlists and all LLM top-3 lists were empty (coverage: LLM candidates 0/9 dev, 0/32 held).
  The reported baseline 0/32 and the McNemar p = 1.5e-05 therefore measure nothing and are not reported as results.
  The failure is visible in the coverage and dev outputs, before the held-out stage; it was found from the empty LLM files, not from the scores.
- What run 1 does show (reported as an ablation, "failure model + checks, no LLM"): design chosen on dev = rank prior, beta 0;
  held-out first 17/32, top 3 20/32, accepted first 19/32 with reliable answers (upper bound). Files kept in run1_invalid/.
- Fixes for run 2 (plumbing only; failure model, pack, prompts, cases, split, parameters unchanged): thinking off (LLM_THINK=0);
  shortlist_llm.py no longer caches empty or incomplete answers and stops with an error if any case gets no answer;
  the notebook refuses to continue after the quick test if the answers are empty.

## Locked files (sha256)
| File | sha256 |
|---|---|
| cases.json | 978530de1ae9bb17f565fbaf955f3730db2a9aeacedaabc736a0f94fa6921c56 |
| shortlists.json | 1305dc4d459974dd0a5839fe768f94203e5d67c68108716905e5929e0d32fa32 |
| fmea_prusa/kb_modes.py | f63ebcea79f41f760205a7aaf6638ecf12ff7659af5090aace11cdc82b4e8469 |
| fmea_prusa/kb_symptoms.py | 8133381e8d12313066dbc6f908da488bc139ed59876b9be71e0f3aef5c84de82 |
| fmea_prusa/engine.py | 5416aead216f8509e512b537de1c5b31f49e059024dea020f640a5abfdc9e464 |
| checkloop.py | 000ed84c86e044fd40bc4c92ac711f8a075def5d3d3d66ee5965f80f140dc9d2 |
| results/design.json | f612c9a1d9c1514cdcb2902490ef571fe41a719ddbfd23a701c9ec231ac9c3b5 |
| pack.txt | e7f0f13fbaa959a697947490846951f4062dcf02943e28dc8d75ba8e0da53a96 |

Locked on 2026-12-22 (before the held-out run).
