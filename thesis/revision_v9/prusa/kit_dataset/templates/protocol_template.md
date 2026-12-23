# Protocol – check-loop replication on <MACHINE> (fill in and lock BEFORE the held-out run)

Date locked: ____  Author: RR

## Data
- Case source: ____ (forum / repair log), collection period ____, inclusion rule ____.
- Text used: the owner's FIRST post only. Label: confirmed part (`primary`) and accepted parts (`ok`), from the thread's resolution.
- Split (fixed before any model run, seed ____): dev = __ cases, held-out = __ cases. Held-out texts not read while building the failure model.

## Failure model
- Built from: ____ (documents). Parts: __, failure modes: __, symptoms: __, links: __.
- Built before / after reading dev cases (state honestly). Wordings refined on dev only: yes / no.

## Language model
- Model and settings: Qwen3.5 27B, temperature 0, seed 42, context ____, thinking on/off ____, runtime (Ollama on Kaggle / local) ____.
- Output used: step-1 candidates (shortlist) and step-3 final top 3 (baseline).

## Design (fixed on dev by `checkloop.py dev`, copied from results/design.json)
- Shortlist: LLM step-1 candidates + failure-model top 3.
- Prior: ____ ; history strength beta: ____ ; checks per case: 3 ; no early stop.

## Primary outcome and analysis (held-out, run once)
- Primary: exact first, "reliable answers, read once" vs LLM baseline, exact McNemar, two-sided, alpha 0.05.
- Secondary: top 3; accepted first; scenarios with 10%/20% reading error and double reading.
- Targets stated in advance: top 3 > 80%, exact first > 70%. Reported whatever the outcome.
- Simulated answers come from the failure model -> results are an upper bound.

## Locked files (sha256)
| File | sha256 |
|---|---|
| cases.json | |
| shortlists.json | |
| fmea_<machine>/kb_modes.py | |
| fmea_<machine>/kb_symptoms.py | |
| fmea_<machine>/engine.py | |
| checkloop.py | |
| results/design.json | |
