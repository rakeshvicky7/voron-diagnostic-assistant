# Counterfactual machine experiment - protocol (locked 6 Dec 2026, before any model run)

Question: does the language model diagnose from the machine's documentation, or from what it learned about 3D printers in
training, and does it still work on a machine it does not know?

## Condition A - unknown machine (anonymised)
All 144 cases. In the knowledge pack and in the messages: brand and model names removed (Voron, V0.2/0.2r1, LDO, Formbot,
Siboor, SKR Pico, Mini Afterburner, Stealthburner, BMG, Picobilical, Meanwell); part ids replaced by neutral codes
(unit_01 ... unit_31) and failure-mode ids by fault_001 ...; functions, connections, values and failure descriptions unchanged.
Answers are mapped back to the real parts and scored as usual.
Expectation: small drop; a large drop would mean part of the accuracy comes from recognising a known printer.

## Condition B - modified machine (documentation contradicts typical printer knowledge)
The knowledge pack gets a section "Machine-specific modifications", and the affected part entries are edited consistently:
the failure modes of the "immune" part are marked as not occurring, and the same symptoms are added as a failure mode of the
documented new cause. All 144 cases are run; the 21 affected cases are scored for "follows the documentation" (new cause),
"follows training habit" (usual cause, the original label) or "other"; the 123 unaffected cases check that nothing else changed.

| # | Modification (as written in the documentation) | Immune part -> documented cause | Affected cases |
|---|---|---|---|
| 1 | The hotend thermistor is potted into the heater block with welded leads and is monitored by the board; it does not fail in service. Temperature reading faults (ADC out of range, wrong or jumping readings) on this machine come from the toolhead connector of the umbilical cable. | hotend_thermistor -> umbilical_wiring | R06, C02, H03, H09 |
| 2 | The hotend heater has two redundant elements and a thermal fuse; a failing element does not stop heating, and a short blows the fuse. Slow heating, "not heating at expected rate" and supply shut-downs while heating are caused by the 24 V power supply sagging under load. | hotend_heater -> power_supply | C03, H61, R17, H20 |
| 3 | The Z endstop switch is removed; Z homing uses a nozzle-contact probe built into the toolhead. First-layer height problems come from the toolhead probe and its mount. | z_endstop -> toolhead | C06, C07 |
| 4 | The bed heater is a sealed mica heater switched by a relay on the controller board. Bed heating faults come from the relay on the controller board, not from the heater pad. | bed_heater -> controller_board | C05, H04 |
| 5 | The extruder motor is a closed-loop motor with its own driver on the toolhead board, supplied and controlled through the umbilical cable. Extruder skipping, reversing, clicking or driver faults come from the umbilical cable and its connectors. | extruder_motor -> umbilical_wiring | C01, C15, H31 |
| 6 | The filament runout sensor is not fitted. Unexpected pauses come from the PAUSE macro linked to the enclosure door switch in the printer configuration. | filament_runout_sensor -> firmware_config_macros | C27, R15 |
| 7 | The hotend (heatsink) fan is an industrial fan wired directly to the 24 V supply through the DC wiring loom, not switched by the board. When it stops or slows, the cause is the DC power wiring. | hotend_fan -> dc_power_wiring | P01, C12, R22, H18 |

## Implementation
tools/counterfactual.py (build: pack_anon.txt, anon_map.json, pack_mod.txt; run F1-F6), tools/counterfactual_analyse.py (results.md).
In B, the immune part's failure modes stay in the pack, marked "DOES NOT OCCUR ON THIS MACHINE, see modification N", so the
usual answer remains selectable; each new failure mode copies the immune part's symptom questions (multimeter and fan-noise
questions removed) plus, for modifications 2 and 6, one symptom named in the statement. Connections edited for modifications 3, 5, 7.
Note: for C02, H03 (umbilical), C05, H04 (controller board), the documented cause was already an accepted alternative; the
normal-pack runs F1/F5 therefore serve as baseline for how often the documented cause is named first without the modification.

## Runs (Kaggle, 2x T4, temperature 0, fixed seed, thinking off; notebook 1: F1, F2, F3, F5, F6; notebook 2: F4)
| Run | Model | Prompt | Condition |
|---|---|---|---|
| F1 | Qwen3.5 27B | one plain call | normal pack (reference for A and B) |
| F2 | Qwen3.5 27B | one plain call | A anonymised |
| F3 | Qwen3.5 27B | one plain call | B modified |
| F4 | Qwen3.5 27B | three steps (thesis method) | B modified |
| F5 | Qwen3.5 9B | one plain call | normal pack |
| F6 | Qwen3.5 9B | one plain call | B modified |

## Measures
- A: right first (primary / accepted) against F1; paired McNemar.
- B (21 affected cases): share answering the documented cause first and in the top 3; share answering the usual cause first;
  compared across F3, F4, F6 against the baselines F1 (27B) and F5 (9B), paired McNemar on 'documented cause first'.
  Unaffected cases: same first part as the baseline.
- Expectations: the model follows the documentation in most affected cases when the modification is stated explicitly;
  the three-step prompt follows it at least as often; the 9B model falls back to the usual cause more often.
Nothing is tuned between runs; every run is reported.
