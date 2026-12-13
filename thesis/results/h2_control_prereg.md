# Pre-registration: H2 follow-up control (written before any run, 30 Nov 2026)

Question: with identical diagnostic content, does organising the facts as one card per component (arm C) improve
fault localisation compared with the same facts as flat one-fact passages (arm CF)?

- Cases: the 58 Study 1 test cases (evaluation/Test_Set_v2.xlsx, ground truth evaluation/ground_truth.csv). These cases
  were already used in Study 1, so this is a follow-up control, not a new held-out evaluation.
- Model and settings: qwen2.5:7b-instruct via Ollama, temperature 0, seed 42, the Study 1 prompt, tools and correction
  rule (src/agent.py, PROMPT=plain). Both arms are run in the same session.
- Arm CF content: every line of every C card as its own passage, prefixed with its component name and id
  (src/tools.py: flat_facts). Text per search capped at the length arm C returns for the same query.
- Primary endpoint: top-3, primary part only (strict), CF vs C, two-sided exact McNemar test, alpha 0.05, no correction.
- Secondary endpoints: top-3 with accepted alternatives; top-1. Reported descriptively with exact McNemar p.
- Effect estimate: difference CF - C with a 95% Newcombe interval for paired proportions.
- Interpretation fixed in advance: if the interval includes zero, the thesis will state that the added value of the card
  organisation was not detected with identical content; only a significant advantage for C supports H2.
- All runs are reported, including failed or invalid answers.
