# Real klippy.log test: protocol (written and locked before any case is collected)

Question: does a REAL klippy.log, read by fixed rules, improve the symptom graph's answer over the first message alone?
(The earlier result, 54 -> 57 first on held-out, used SIMULATED logs and is optimistic.)

## Cases
- Source: public threads on klipper.discourse.group (the Klipper project's own forum, where posters are asked to attach klippy.log).
- Any printer (Voron 0.2 threads are rare); the fault must map to one of the 31 parts of the Voron 0.2 symptom graph.
- Include a thread only if ALL hold:
  1. the original poster attached a klippy.log in the first post or before the cause was found;
  2. the cause is confirmed: the original poster says what fixed it, or an answer is marked "solved" and the poster agrees;
  3. the confirmed cause maps to one part (primary) of the 31; other parts that would lead to the same fix may be accepted (lenient).
- Exclude: threads already used in any earlier test set; causes outside the 31 parts (counted and reported); threads where the log was taken after the fix.
- Collection: screen threads in search order until 25 cases are found or 100 threads are screened. Every screened thread and the reason for skipping it is recorded in screened.csv.
- The first message is the poster's first post text, as written (including any error text the poster pasted). Attachments and later posts are not added.
- Expected answers (primary, accepted) are written into cases.json and the file is hashed (cases.lock) BEFORE the engine is run on any case.

## Log reader (fixed before collection)
tools/real_log_test.py, function real_to_reader(): changes only the FORMAT of a real log so the existing rule reader (src/twin/sim_log.py read_log) can read it:
- the printer.cfg dump inside the log is removed (it holds option names, not events);
- error and shutdown lines become "!! <message>": "Transition to shutdown state: X", "MCU '...' shutdown: X", lines that start with "!! ", and lines matching one of the 12 KLIPPER patterns;
- a shutdown with reason "Command request" (the user pressed emergency stop / restart) is ignored;
- "extruder: target=T temp=X" in Stats lines becomes "extruder: temp=X".
No rule of the reader is changed. Same reader, same confidences as the simulated-log test.

## Analysis
- Primary: first message alone vs first message + log evidence (log evidence added only for symptoms the text did not already give, as in tools/waterfall.py). Messages only: the temperature-curve checks are switched off because their thresholds were set for the simulator, and real logs do not start at room temperature.
- Secondary: with the temperature-curve checks on.
- Scores: correct part first (lenient = any accepted part; strict = primary part), top 3. Exact McNemar (two-sided) on first-place, Newcombe paired 95 % interval.
- Report also: how many logs gave any symptom, how many gave a symptom the text did not already have.
- Engine: thesis default (all experimental switches off), symptom graph only, no language model.
- Expectation stated in advance: with about 20 cases, only a large effect can be significant; a null result is reported as it is.
- Nothing is tuned after seeing results. Nothing goes into the thesis without RR's approval.

## Addendum 1 (written before any case was selected; only one thread opened, as a format test)
- Logs are fetched with the session's web-fetch tool. It returns text only and cuts long files at about 65,000 characters (long lines at about 1,570). So: threads whose log is attached only as .zip or .gz are skipped (reason recorded); logs are read as returned (possibly cut), and this is reported as a limitation.
- Format test only (not a case): thread 22741 (no confirmed cause, so it would not qualify anyway) gave hot_not_heat from its log.

## Addendum 2 (written after collection, BEFORE any case was run)
- Collection stopped early at 8 cases after 53 threads screened (not 25 cases / 100 threads). Reason: yield was low (most solved threads are probe/CAN/software topics, already used in earlier test sets, unconfirmed, or have zipped logs), and each thread costs a lot of reading. This run is therefore a PILOT, reported as such; no significance claim is possible with n = 8.
- Small logs that the fetch tool returned inline (one case, 9040) were saved as a verbatim excerpt of all event lines (Stats lines left out, so the secondary curve analysis cannot see that case's temperatures).
