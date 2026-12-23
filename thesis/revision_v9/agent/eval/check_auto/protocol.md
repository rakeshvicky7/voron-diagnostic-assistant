# Automatic-check test: protocol (written before any run, 21 Dec 2026)

**Question:** the thesis targeted-check test (H2) gave Nemotron one check *written by someone who knew the cause* and recovered 28 of 43 remaining misses. Does a check **chosen automatically by the failure model, without the label**, also help Nemotron, with the answer given as the result expected under the confirmed fault?

## Cases and input
- **Cases:** the same 43 cases as H2/H3 (`eval/check_test/checks.json`): Nemotron 3 Ultra's misses with the detailed report (H1).
- **Message:** the first report + the later thread facts (exactly as H1), followed by "Results of further checks made at the machine:" and one line per check, in the form "question? Answer: Yes/No."
- **Settings:** prompt, knowledge pack, model and settings identical to H1–H3 (single call, `CF_ANSWER_RULE=1`).

## How the checks were made (`/rework/step2_check_selection/step2.py`, candidate set A)
- **Candidates:** Nemotron's H1 top 3, weighted 0.5 / 0.3 / 0.2. Failure modes within each part are weighted by the failure model's posterior for the detailed report.
- **Choice:** the failure model picks the yes/no symptom question (look, listen, feel, screen, test or measure; not "context") with the highest information gain about the part per unit of effort. **The label is not used.**
- **Answer:** Yes if P(yes | confirmed part) ≥ 0.5 under the failure model; this is the expected result under the confirmed fault.
- **Sequence:** up to three checks, each chosen after updating with the previous answers. 41 of 43 cases have three.

## Runs
| Run | What Nemotron receives after the detailed report |
|---|---|
| **H4** | the first automatic check only |
| **H5** | all automatic checks (up to three) |
| **H6** | the same procedure, but the first answer is wrong (flipped); the later checks are chosen after that wrong answer and answered correctly |

## Endpoints (fixed now)
- **Primary:** exact first-rank count on the 43 cases for H5. It is compared descriptively with H2 (28), and paired with an exact McNemar test (H5 vs H2).
- **Secondary:**
  - H4 vs H2;
  - H5 vs H4 (does more than one check help?);
  - H6 vs H5 (damage from one wrong reading when two correct readings follow);
  - accepted first and exact in the top 3.

## Interpretation fixed in advance
- **H5 ≥ 28:** automatic selection matches fault-informed checks.
- **H5 between 14 and 27:** automatic selection works partly.
- **H5 < 14:** it does not work with Nemotron as interpreter.
- **Limitation:** the answers come from the failure model's symptom links, not from the real machine or the thread. The test measures how Nemotron uses automatically chosen, failure-model-consistent results, not how often a real technician's reading would agree.

## Locked files (sha256)
- `eval/check_auto/checks_auto.json`: ca1abacdf5c43112db6e234376f64ae4602809490456c1c1030d378afadb472e
- `eval/check_auto/checks_auto_mislead.json`: 959ce9e34b65581ad56fc46671797ea0f9e21898043399ff7c26a2a17605fbd4
- `tools/counterfactual_auto.py`: 0f217351712d7642e64633b89529a2ff75090eb0c335a444361d41384aa3a51f
- `tools/check_auto_score.py`: cd3cb93e970ec1b48345216e0fa99bbf8a2d694f19b68d605674f0a3d0ef7a19
