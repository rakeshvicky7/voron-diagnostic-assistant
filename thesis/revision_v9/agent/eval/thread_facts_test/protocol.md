# Thread-facts test: does the model find the faulty part when it has (nearly) the full information? (written 7 Dec 2026, before any run)

## Question
The cause coding suggests that most misses are "consistent with missing information": the first report fits several parts.
If that is right, adding what the owner reported later in the thread (further observations, checks done, parts ruled out),
without the final fix, should raise exact-first accuracy, most of all on the cases coded "missing information". If the
model still fails with these facts, the limit lies in the model or the knowledge, not only in the first report.

## Material
- eval/thread_facts/all_facts.json: facts for 86 held-out cases (all 32 test_H + 54 of test_B–G), written earlier for
  the questioning loop by an AI reader from each forum thread, with the instruction to leave out the confirmed cause
  ("cause_to_leave_out" in eval/thread_facts/job_*.json). 25 of the 30 Qwen "missing information" cases have facts.
- Leak screen, fixed now (tools/facts_score.py): a case is flagged if any fact reports a successful fix ("no longer",
  "now works", "solved", ...) without a negation ("did not", "still", ...). Flagged now: H08 H44 R25 R28. Results are
  reported with and without the flagged cases.

## Runs (tools/counterfactual.py run H1)
H1 = exactly G1 (normal knowledge pack, single call, same system prompt and settings) with the facts appended to the
first report under "Further facts the owner reported later in the same thread (observations and checks; the final fix
is not included)". Models: Nemotron 3 Ultra 550B (NVIDIA free endpoint) and Gemini 3.5 Flash Lite (free API); each is
paired with its own G1 run on the same 86 cases.

## Measures
Exact part first (primary), accepted first, exact top 3; paired exact McNemar (G1 vs H1) per model; subsets: all 86,
test_B–G, test_H, the 25 "missing information" cases, evidence status E; with the leak-flagged cases removed. The cases
still wrong with the facts are listed with the part ranked first instead.

## Expectations stated in advance
- Exact first rises clearly with the facts, most on the "missing information" cases.
- A remainder stays wrong; these are the cases where the thread facts still do not separate the parts (the deciding check
  was never reported) or where the model ignores a separating fact.

## Limits
Facts were written by an AI reader, not by the owners; a fact may hint at the cause despite the instruction (leak screen
reduces but does not remove this). The facts include checks the owner did over days, so this is an upper bound for
"information a technician could collect", not a first-contact scenario. The facts were used before in the questioning
loop (Study 4); no fact was changed for this test.
