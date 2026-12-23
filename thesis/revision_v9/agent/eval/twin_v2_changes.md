# Virtual printer v2: engineering review and fixes (29 Nov 2026)

Found by an engineering review of the twin (healthy behaviour, all 47 fault modes, reproduction of the walkthrough cards),
before any real-case test of twin-based diagnosis. The previous version is kept in src/twin/archive_v1/.
Note: earlier results that used twin logs (waterfall step 2, full combined test) were produced with v1.

| # | Problem found | Fix |
|---|---|---|
| 1 | Healthy hotend settled at 245 C for a 250 C target, bed at 88.8 for 90 (integral term clamped too hard) | Klipper-style anti-windup: integral limited so that Ki x integral <= max power. Healthy printer now holds 250.0 / 90.0 C |
| 2 | A slot the simulated fault does not touch counted as a contradiction of a normal observation | Such a slot now agrees with the healthy printer's answers (diagnose._same) |
| 3 | Drifted thermistor invisible (wrong cold reading only in the log) | New observation 'cold_reading' + measurements hotend_cold_c / bed_cold_c; log reader extracts them |
| 4 | Toolhead-cable fault showed 'only while heating' | The simulation records whether a failure was motion-linked; 'when' = 'Only when the head moves' |
| 5 | 'when' and 'onset' fixed per fault | Random events (host, MCU, wiring, mains) perceived as 'Randomly' in 2 of 3 runs; onset is a spread (main answer 60 %, alternatives 40 %; 'after a change' for faults that follow re-assembly) |
| 6 | Bed resistance 'open' was text, ignored by the engine | Open circuit = 99999 ohm (OL) |
| 7 | Close faults could not be separated (nozzle vs extruder motor, Z parts, pulley vs motor) | Standard technician checks added: push filament by hand, extrude slowly at 2 mm/s, move bed by hand, bed with lead-screw nut loosened, push the Z endstop, press the bed corners, pulley pen marks |
| - | Host computer modelled only as 'Timer too close' (no webcam / SD card / undervoltage behaviour) | Not fixed: documented as a known gap |

## Results before -> after (eval/twin_diagnosis_ideal.md, eval/twin_walkthrough.md)

| Test | v1 | v2 |
|---|---|---|
| Ideal, full observation (186 simulated printers): right first | 98 % | 100 % |
| Ideal, report only: right first | 85 % | 90 % |
| Ideal, report + up to 5 checks (mean 3.4): right first | 92 % | 99 % |
| Walkthrough cards, original coding: right first / top 3 | 7/10, 9/10 | 8/10, 10/10 |
| Walkthrough cards incl. lines matching the new checks: right first / top 3 | - | 10/10, 10/10 (not independent: checks added after the first run) |
| Klipper log alone (31 parts): right first / top 3 | 10 / 14 | 11 / 16 |

The ideal-condition numbers are circular (the twin makes and solves the cases): they are the ceiling of the method when the
machine model is right. The real-case test (Qwen-extracted observations, 101 held-out cases) is the independent check.
