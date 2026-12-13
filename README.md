# Voron 0.2 diagnostic assistant

A document-grounded assistant that helps a technician find the faulty part of a Voron 0.2r1 3D printer from a description in plain words, and guides the repair. It is the research artefact of the M.Sc. thesis *Can AI Diagnose a Machine from Its Design Documentation? An Exploratory Study of Language-Model Methods, Their Behaviour and Their Limits* (IU International University of Applied Sciences, 2026). Runs fully offline on a Windows laptop.

- **Archived version (DOI):** [10.5281/zenodo.25164614](https://doi.org/10.5281/zenodo.25164614) (v1.0.0, as submitted with the thesis; [all versions](https://doi.org/10.5281/zenodo.25164613))
- **Thesis results (every case, every configuration, stored answers):** inside the assistant at https://voron-diagnostic-assistant.onrender.com/results, and as a static copy at https://rakeshvicky7.github.io/voron-diagnostic-assistant/
- **Live demo:** https://voron-diagnostic-assistant.onrender.com (free hosting: the first visit after a quiet period takes about a minute to wake up)
- **Thesis evidence:** the [`thesis/`](thesis/) folder holds the research code as used in the experiments, the 144 cases, the protocols and every stored model output. `python thesis/reproduce_all.py` re-checks the main results in about a minute without a GPU; [`thesis/REPRODUCE.md`](thesis/REPRODUCE.md) maps each table of the thesis to its data and script.

## What it does

- **Repair assistant:** the user describes the problem; the assistant ranks the parts to check, says what to check and why, and gives repair steps. A simulation mode replays the fault on a virtual printer (official Voron CAD in 3D) so the user can compare it with the real machine.
- **Assembly guide:** all assemblies of the CAD model are laid out and assembled step by step (order of the official manual), with a chat that explains how parts work and connect.
- **Learns from use:** a part confirmed as faulty is saved and recognised faster next time.

## How it works

| Piece | Folder | Job |
|---|---|---|
| Symptom graph (FMEA) | `src/fmea/` | 31 parts, 67 failure modes, 106 symptoms with about 600 wordings, checks, repair steps and sources |
| Diagnosis engine | `src/fmea/engine.py` | description -> symptoms -> failure modes -> ranked parts; optional yes/no questions |
| Language model reading | `src/agent.py` (Ollama, qwen2.5:7b-instruct) | re-ranks the suspects ("arm G", graph RAG) |
| Virtual printer | `src/twin/` | simulates the effect of each fault and of machine settings |
| Assembly guide | `src/assembly/`, `data/assembly_steps.json` | 14 assembly steps and part questions |
| Pages and server | `src/assistant_v2/` | Home, Assembly, Repair pages; three.js is bundled in `static/vendor` |

## Run it (Windows)

1. Install Python 3.12 and the packages: `py -3.12 -m pip install -r requirements.txt`
2. Optional, for full mode: install [Ollama](https://ollama.com), then `ollama pull qwen2.5:7b-instruct` and `ollama pull nomic-embed-text`
3. Double-click `start_assistant.bat`. The browser opens at http://localhost:8900

Without Ollama the assistant still works (symptom graph only). Details: `SETUP_WINDOWS.md`.

## Results (as reported in the thesis)

Evaluation on 101 held-out cases (87 real forum cases, 14 constructed), exact faulty part ranked first, from the owner's initial report:

| Configuration | Right part first (of 101) |
|---|---|
| Failure model with Bayesian ranking (M5, what the online demo runs without a language model) | 28 |
| Qwen3.5 27B with the knowledge pack, three steps / single call | 36 / 40 |
| Nemotron 3 Ultra, single call | 41 |
| Gemini 3.5 Flash Lite, single call | 46 |

On the final locked batch of 32 cases the frozen failure model found 5. In Study 1 (58 faults, Qwen2.5 7B) component cards raised the exact part among the first three from 20 to 33. Most misses were near misses: for three-step Qwen3.5 27B, 45 of 65 misses concerned a part the model had already considered. All figures, their limits and the statistics are in the thesis; `thesis/reproduce_all.py` recomputes them.

Earlier development figures in `FINAL_MODEL.md` and `DEMO.md` (for example "65 % right part first on 69 cases", 15 November 2026) used an earlier case set and counted accepted alternatives; they are superseded by the thesis results above.

## Third-party material

- Voron 0.2r1 CAD model, assembly manual and documentation: [VoronDesign](https://github.com/VoronDesign), GPLv3. The STEP file is not stored here; `tools/cad/convert_step.py` converts it to `static/cad/voron02r1.glb`.
- three.js 0.160.0 (MIT) in `src/assistant_v2/static/vendor/`.
- Experiment arms D and E also used a third-party 3D-printing troubleshooting guide (`data/indexes/chunks_D.jsonl`). It is not included in the public version, and the saved D/E answers that quoted it are blanked (their scores are kept). The final model does not use it; only re-running arms D and E needs it.
- The held-out cases in `data/heldout_cases*.json` are short summaries of public forum threads, each with its source link.

## Knowledge graph as a spreadsheet

`Voron_FMEA_Knowledge_Graph.xlsx` contains all data of the symptom graph (parts, settings, failure modes, symptoms, wordings, links with probabilities, repair steps, part links, source audit). It is rebuilt from the code with `py -3.12 tools_build_kg_excel.py`.

## Other documents

`FINAL_MODEL.md` (final model and results), `SETUP_WINDOWS.md` (step-by-step setup), `BUILD_PLAN.md` (original experiment plan, arms A to E), `GRAPH_VERSION_CHECKLIST.md`.

## Licence and citation

Code: MIT licence (`LICENSE`). Material derived from the Voron project (CAD model, documentation excerpts, knowledge pack text) remains under the Voron licence (GPLv3). Forum cases are short paraphrases with links to their public sources. To cite the work, see `CITATION.cff`.

