# Transfer kit: replicate the check-loop experiment on a Prusa printer

You are helping RR (M.Sc. thesis, IU) replicate on a **Prusa** printer an experiment first run on a **Voron 0.2r1**.
RR has collected the Prusa documents and test cases. This kit has everything else: the method, working code, the Voron
example data that reproduces the Voron result, templates and rules. Read this file fully before doing anything.

## 1. What is being tested (one sentence)
Design documentation lets a language model rank likely faulty parts; **localisation comes from discriminating checks at
the machine, chosen from the documentation-derived failure model without knowing the fault.** On the Voron this raised
exact first place from 36% to 61% and top 3 from 69% to 84% on 101 held-out cases (simulated reliable technician).
The Prusa run tests whether this transfers to a second machine.

## 2. The assistant (multi-layer)
1. **LLM ranks suspects** – Qwen3.5 27B reads the knowledge pack + the owner's first report and runs three steps
   (analyse → check → self-critique). Step-1 candidates form the shortlist; the step-3 top 3 is the **baseline**.
2. **Widen the shortlist** – add the failure model's own top 3 (they miss different cases: Voron 81 + 57 → 89 of 101).
3. **Failure model chooses up to 3 checks** – yes/no observations (look, listen, screen, feel, test, measure; not
   "context"), by information gain per effort, **without the label**.
4. **Answers** – simulated: what the confirmed fault would show according to the failure model ("simulated technician").
   Scenarios: reliable; 10%/20% reading error; symptom shows only sometimes. Optional verification: each check read
   twice, a third reading on conflict.
5. **Update** with Bayes (yes/no confidence 0.9/0.7) → final ranking restricted to the shortlist.

Answers are simulated by the same failure model that chooses and interprets them → **upper bound**. Always say so.

## 3. Folder contents
| Path | What |
|---|---|
| `kit/checkloop.py` | The experiment: stages `coverage`, `dev`, `held`, `diag` (machine-independent) |
| `kit/shortlist_llm.py` | LLM three-step reasoner (thesis prompts, generalised); writes shortlists + baseline top 3 |
| `kit/build_pack.py` | Builds the knowledge pack text from a failure model (+ optional parts_info.json) |
| `kit/merge_llm.py` | Copies the LLM baseline top 3 into cases.json |
| `kit/fmea_voron_reference/` | The Voron failure model + engine (the template to copy for Prusa) |
| `voron_example/` | Voron cases.json, shortlists.json, thesis knowledge pack, and `results/` (expected outputs) |
| `templates/` | cases_template.json, protocol_template.md |
| `reference/` | Voron results of steps 4–6, Appendix D (failure model maths and parameters) |

## 4. First: prove the kit works (5 minutes)
From `kit/`:
```
python checkloop.py coverage --fmea fmea_voron_reference --cases ../voron_example/cases.json --shortlists ../voron_example/shortlists.json --out ../voron_example/check
python checkloop.py dev      (same arguments)
python checkloop.py held     (same arguments)
python checkloop.py diag     (same arguments)
```
Expected (must match `voron_example/results/*.md`): coverage held 89/101 for the combined shortlist; dev chooses
prior = mix (36/43) and beta = 0; held: baseline 36/101 first, 69 top 3; reliable answers 61 first, 84 top 3;
paired 29 gained / 4 lost, p = 1.1e-05; diag 12 / 11 / 12 / 5. If not, stop and fix before touching Prusa data.
Python 3.10+, standard library only.

## 5. Rules (non-negotiable)
1. **Split first.** Fix dev / held-out before any model run (fixed random seed; suggested ≈30% dev, ≥ 60 held-out if possible).
   Do not read held-out texts while building the failure model.
2. **Text = owner's first post only.** No later replies, no solution text. Labels from the thread's resolution:
   `primary` = confirmed part, `ok` = all parts the thread accepts (always include primary).
3. **Every design choice on dev only** (`checkloop.py dev` does this). Fill `templates/protocol_template.md`, record sha256 of
   the listed files, then run `held` **once**. Any later change = new experiment, reported as such.
4. **Report every result**, including failure to beat the baseline. Targets (top 3 > 80%, first > 70%) are stated in advance,
   not tuned towards.
5. **API keys never in files or chat.** RR sets them in his own shell. Prefer local Ollama / Kaggle (free, no key).
6. **Do not invent data.** If a label is unclear, mark the case and ask RR; exclude by a stated rule, not by result.
7. Write for RR in simple, clear English; keep technical terms.

## 6. Step by step for Prusa
### A. Cases → `prusa/cases.json`
Format: `templates/cases_template.json`. Part ids must be exactly the failure model's part ids (decide the part list first, B1).

### B. Failure model → `kit/fmea_prusa/` (copy `fmea_voron_reference/`, then replace content)
1. **Parts** (≈25–35) from the bill of materials / documentation, at the level a technician replaces or adjusts
   (e.g. `hotend_thermistor`, `extruder_gears`, `firmware_config`, `filament_material`, `slicer_settings`).
2. **Failure modes** per part from five questions, each with a source tag (`src`):
   which **settings** can be wrong (firmware / config docs); what can **wear, break or fail electrically** (BOM);
   what can be **loose or misassembled** (assembly manual); which **error messages** point to it (firmware docs);
   what follows **physically** from how the part works (state the reasoning, tag PHY).
   Each mode: `dict(id, part, name, prior (1.0 normal, 0.6 rare), s={symptom_id: P}, check, src)` in `kb_modes.py`.
3. **Symptoms** in `kb_symptoms.py`: `id: (yes/no question for the person at the machine, type, [4–8 wordings people use])`.
   Types: look, listen, screen, feel, test, measure, context. P scale: 0.9 almost always, 0.7 usually, 0.5 often, 0.3 sometimes.
   Add **measure/test checks** generously (multimeter values, swap tests): on the Voron, 12 of 40 remaining misses were
   pairs of parts the available checks could not separate, and only 6 of 106 symptoms were measurements.
4. `kb_fixes.py`: `{mode_id: [repair steps]}` (not used by the experiment; may be short).
5. **Engine machine-specific blocks** in `engine.py` – replace, keep the logic:
   `KLIPPER` (firmware error messages → symptom ids; use the Prusa firmware's documented messages), `MENTION` (regex for
   part names people write), `QUALITY` (ids of print-quality symptoms in your symptom list), `PRINTS_FINE`, `STOP` (fine as is).
   Keep all parameters of Appendix D unchanged (leak 0.03/0.12, named-part factor 3, yes/no 0.9/0.7, costs).
   `knowledge.py` reads the Python files when `F_KB=py` (set automatically by the scripts); `kb_effects.py`, `semantic.py` are off by default.
6. Sanity check on **dev** texts only: `python -c "import os;os.environ['F_KB']='py';from fmea_prusa import engine as E;print(E.rank_text('<dev text>',5))"`.
   Wordings may be improved on dev cases; record how many changes were made.

### C. Knowledge pack
`python build_pack.py --fmea fmea_prusa --machine "Prusa <model>" --parts_info prusa/parts_info.json --out prusa/pack.txt`
(`parts_info.json` optional: function, connections, correct values per part — makes it closer to the Voron pack, see
`voron_example/voron_knowledge_pack_thesis.txt`.) Aim ≤ 15k tokens.

### D. LLM run (RR runs it; Kaggle or local Ollama with `qwen3.5:27b`)
```
set LLM_MODEL=qwen3.5:27b
python shortlist_llm.py --fmea fmea_prusa --machine "Prusa <model>" --pack prusa/pack.txt --cases prusa/cases.json --out prusa/llm_out
python merge_llm.py prusa/cases.json prusa/llm_out/llm_top3.json
```
Test first with `--only <two dev ids>`. Answers are cached, so it can be resumed. Record model, context, thinking on/off.

### E. Experiment
```
python checkloop.py coverage --fmea fmea_prusa --cases prusa/cases.json --shortlists prusa/llm_out/shortlists.json --out prusa/results
python checkloop.py dev   ...      → fill and lock protocol (sha256)
python checkloop.py held  ...      → ONCE
python checkloop.py diag  ...
```

## 7. What to give back to RR (and to the Voron thread)
1. `prusa/results/coverage.md, dev.md, held.md, diag.md`, the locked protocol, failure-model counts
   (parts, modes, symptoms, links, wordings), case counts per split.
2. One table side by side: Voron vs Prusa — baseline first/top 3, checks first/top 3, accepted first, paired p, miss reasons.
3. Honest notes: when the failure model was built relative to reading cases; any excluded cases and the rule; deviations.

## 8. Known limits to state in the write-up
- Simulated answers from the failure model → upper bound; real answers (from thread records or a technician) will be lower.
- Forum cases: owners post hard or unusual faults; labels come from what the thread accepted.
- Small dev sets make design choices noisy; history priors from few cases did not help on the Voron (step 6).
- One LLM run; run-to-run variation not included.
