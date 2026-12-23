# Prusa replication – what is ready and what you run

Everything up to the language-model step is built. You run the LLM step and the experiment on your machine (Kaggle or local Ollama).
The rules of `README_FOR_CLAUDE.md` section 5 apply.

## 1. What is in this folder
| Path | What |
|---|---|
| `prusa/cases.json` | 30 cases, split fixed (seed 42): 9 dev, 21 held-out. Text = paraphrased opening post; `primary`, `ok`, `source`, plus `model` and `label_basis` (H/MH/M) for your reporting |
| `prusa/parts_info.json` | function, connections and correct values per part (from the handbooks, manuals, error list, schematic) |
| `prusa/pack.txt` | knowledge pack for the LLM, about 12.5k tokens (Voron pack: about 10.6k) |
| `prusa/protocol.md` | protocol, filled as far as possible; you fill the LLM settings and the design, then lock it |
| `kit/fmea_prusa/` | the Prusa failure model: 31 parts, 69 failure modes, 144 symptoms (26 measure/test), 449 links, 700 wordings |
| `kit/lock_protocol.py` | new helper: writes the sha256 of all locked files into protocol.md |
| `voron_example/check/` | my rerun of the Voron example (see section 4) |

## 2. Commands (Windows `cmd`, from the `kit` folder)
```
cd kit
set LLM_MODEL=qwen3.5:27b

:: 1. quick test on two DEV cases only
python shortlist_llm.py --fmea fmea_prusa --machine "Prusa MK4 / MK4S / CORE One" --pack ../prusa/pack.txt --cases ../prusa/cases.json --out ../prusa/llm_out --ctx 24576 --only PR001,PR004

:: 2. all 30 cases (cached, can be resumed)
python shortlist_llm.py --fmea fmea_prusa --machine "Prusa MK4 / MK4S / CORE One" --pack ../prusa/pack.txt --cases ../prusa/cases.json --out ../prusa/llm_out --ctx 24576
python merge_llm.py ../prusa/cases.json ../prusa/llm_out/llm_top3.json

:: 3. experiment
python checkloop.py coverage --fmea fmea_prusa --cases ../prusa/cases.json --shortlists ../prusa/llm_out/shortlists.json --out ../prusa/results
python checkloop.py dev      --fmea fmea_prusa --cases ../prusa/cases.json --shortlists ../prusa/llm_out/shortlists.json --out ../prusa/results
::    -> copy prior and beta from ../prusa/results/design.json into protocol.md, fill model/context/thinking, then lock:
python lock_protocol.py --fmea fmea_prusa --prusa ../prusa
python checkloop.py held     --fmea fmea_prusa --cases ../prusa/cases.json --shortlists ../prusa/llm_out/shortlists.json --out ../prusa/results
python checkloop.py diag     --fmea fmea_prusa --cases ../prusa/cases.json --shortlists ../prusa/llm_out/shortlists.json --out ../prusa/results
```
On Kaggle use `export` instead of `set` and `/` paths. Write down: model tag, context, thinking on/off, runtime.
`merge_llm.py` writes the baseline into `cases.json`, so lock the protocol after the merge (the script hashes the merged file).
Run `held` once. Any change after that is a new experiment and must be reported as one.

## 3. What I checked
- All 69 failure modes point to existing symptoms; all 31 parts have at least one mode; every symptom is used.
- Error screens are read from the firmware's own titles (PREHEAT ERROR, THERMAL RUNAWAY, MINTEMP/MAXTEMP, HOMING ERROR, fan not spinning, ...)
  and from the codes 13xxx (MK4), 26xxx (MK4S), 31xxx (CORE One) in `buddy-error-codes.yaml`.
- Cross-talk test on the wordings themselves (does one symptom's wording trigger another symptom?): the worst pairs were fixed. This used no case text.
- Dry run on the 9 dev cases with an empty LLM shortlist: `coverage` and `dev` run without errors; `held` runs (I ran it on a dev-only copy, so no
  held-out result exists yet). Failure model alone on dev: confirmed part ranked 1st in 3 of 9, top 3 in 9 of 9.
  That dev number is not a result: the dev design (prior, beta) must be chosen again after your LLM run.

## 4. Kit check on the Voron example (README section 4)
Python 3.13 here. Matches the expected results on every headline number:

| | Expected | My run |
|---|---|---|
| dev design | mix, beta 0 | mix, beta 0 |
| held baseline first / top 3 | 36 / 69 | 36 / 69 |
| held reliable answers first | 61 | 61 |
| held reliable answers top 3 | 84 | 85 |
| paired gained / lost, p | 29 / 4, 1.1e-05 | 29 / 4, 1.1e-05 |
| coverage, combined shortlist (held) | 89/101 | 90/101 |
| diag reasons 1 / 5 | 12 / 5 | 11 / 6 |

The one-case difference is R20: the failure model gives five parts exactly the same score, and the tie is broken differently on this Python
version. Not a bug in the kit, but it means ties can change a result by one case between computers. Run all Prusa stages on one computer.

## 5. Honest notes for the write-up
1. **The failure model was not built blind.** I collected and labelled all 30 threads (held-out included) before writing the failure model.
   I wrote it from the documents, tagged every mode with its source, and removed about 100 wordings that echoed case texts, but the cases
   may still have shaped which modes and symptoms I included. This favours the failure model and the check loop, so the Prusa result is
   an upper bound twice: simulated answers, and a failure model written by someone who had seen the cases.
   **Cleaner option:** have the failure model rebuilt by someone (or a fresh AI session) that is given only the documents and the part list,
   never the cases, and use that version. The current one can then be reported as a sensitivity check.
2. **The LLM baseline is not affected by this:** the LLM sees only the pack and the opening post. But the pack is generated from the same failure model.
3. **Small sample:** 21 held-out cases. Report percentages with their counts (e.g. 13/21), and the McNemar counts. p < 0.05 needs at least 6 discordant
   cases all in favour of the checks.
4. **Paraphrased texts:** the opening posts are paraphrased, as in the Voron set. Some posts mention things the owner already tried (e.g. "lubricated the rods",
   "tried cold pulls"); the reader can take these as symptoms. Same weakness as on the Voron.
5. **Labels:** assigned by me from the thread resolutions, not checked by a second person yet. 9 of 30 are evidence level M (diagnosis given, repair not
   confirmed). Report results for H+MH only as a secondary analysis if possible.
6. **Part list changes vs Voron:** no separate `filament_material` part (wet or poor filament sits under `ptfe_filament_path`); new parts for the Prusa
   design: `loadcell`, `loveboard_toolhead_cable`, `network_module`, `display_knob`, `enclosure_chamber`.
7. **Mixed models:** MK4, MK4S and CORE One share the Nextruder, xBuddy and firmware, but differ in motion (bedslinger vs CoreXY) and chamber. One failure
   model covers all three; this is a simplification to state.

## 6. Table to fill for the comparison (README section 7)
| | Voron 0.2 (thesis) | Prusa (pilot) |
|---|---|---|
| Held-out cases | 101 | 21 |
| Baseline LLM exact first / top 3 | 36 / 69 | __ / __ |
| Shortlist coverage (combined) | 89 / 101 | __ / 21 |
| Checks, reliable: exact first / top 3 | 61 / 84 | __ / __ |
| Checks, reliable: accepted first | 77 | __ |
| Paired gained / lost, McNemar p | 29 / 4, 1.1e-05 | __ / __, __ |
| 10% reading error, read twice: first | 58.5 | __ |
| Misses (diag): not on shortlist / leader accepted alt. / checks could not separate / separated but still lost | 12 / 11 / 12 / 5 | __ |
| Failure model built blind to held-out cases | yes | no (see 5.1) |

## 7. v2: new held-out set collected after the failure model was frozen (`prusa_v2/`)
Why: in v1 the failure model was written after its author had read all 30 cases (failure model alone: 19/21 held-out in top 3).
v2 keeps the 9 v1 dev cases and replaces the held-out set with 32 new threads (PN001-PN032) collected after the freeze.
The failure model, pack and prompts were not changed (hashes in `prusa_v2/protocol.md` and `prusa_v2/collection/FROZEN_before_new_cases.txt`).

Contamination check, failure model only (no LLM): top 3 contains the confirmed part in 20/32 new cases (v1: 19/21, Voron: 57/101).

Before running: check the labels. `prusa_v2/collection/cases_v2.csv` has, for every case, the thread link, the label, the evidence level
and a one-line note of who confirmed the fix (`confirmed_by`). Change a label only from the thread, never from a model result.
If you change a label, rerun nothing else first; just use the edited `prusa_v2/cases.json`.

Commands (same as section 2, with the v2 folder; the cache from a v1 run is reused for the 9 dev cases):
```
python shortlist_llm.py --fmea fmea_prusa --machine "Prusa MK4 / MK4S / CORE One" --pack ../prusa_v2/pack.txt --cases ../prusa_v2/cases.json --out ../prusa_v2/llm_out --ctx 24576
python merge_llm.py ../prusa_v2/cases.json ../prusa_v2/llm_out/llm_top3.json
python checkloop.py coverage --fmea fmea_prusa --cases ../prusa_v2/cases.json --shortlists ../prusa_v2/llm_out/shortlists.json --out ../prusa_v2/results
python checkloop.py dev      --fmea fmea_prusa --cases ../prusa_v2/cases.json --shortlists ../prusa_v2/llm_out/shortlists.json --out ../prusa_v2/results
(fill the ____ in ../prusa_v2/protocol.md)
python lock_protocol.py --fmea fmea_prusa --prusa ../prusa_v2
python checkloop.py held     --fmea fmea_prusa --cases ../prusa_v2/cases.json --shortlists ../prusa_v2/llm_out/shortlists.json --out ../prusa_v2/results
python checkloop.py diag     --fmea fmea_prusa --cases ../prusa_v2/cases.json --shortlists ../prusa_v2/llm_out/shortlists.json --out ../prusa_v2/results
```
On Kaggle use `prusa_checkloop_kaggle_v2.ipynb` (it does exactly this and zips `prusa_v2_results.zip`).

Honest notes for v2: the cases were unseen when the model was written, but the same assistant collected, paraphrased and labelled them;
32 cases is still a pilot; report v1 (contaminated) and v2 side by side and treat v2 as the main held-out result.

## 8. Important: thinking must be off (found in v2 run 1)
With thinking on (the model default), Qwen3.5 spends its whole token budget thinking and returns no answer. Run 1 of v2 therefore had
empty LLM output for all 41 cases (see prusa_v2/protocol.md, "Run history"). Use THINK = "0" (LLM_THINK=0). shortlist_llm.py now refuses
to cache empty answers and stops with an error; check that coverage shows LLM candidates > 0 before going on.
