# Second, independent AI reviewer (Gemini) on the answer labels

144 cases given blind and shuffled; 144 answered; 0 marked unclear or invalid; 0 missing.

| Measure | Value |
|---|---|
| Gemini first choice is an accepted answer | 100/144 (69 %) |
| An accepted answer in Gemini's top 3 | 129/144 (90 %) |
| Exact agreement on the primary part | 47 % |
| Cohen's kappa, primary part (chance agreement 6 %) | 0.43 |

Kappa reading (Landis and Koch): 0.61-0.80 substantial, above 0.80 almost perfect.

| Case set | n | First choice accepted | Top 3 |
|---|---|---|---|
| practice | 15 | 12/15 (80 %) | 14/15 (93 %) |
| test_A | 28 | 19/28 (68 %) | 24/28 (86 %) |
| test_B | 30 | 21/30 (70 %) | 27/30 (90 %) |
| test_C | 9 | 8/9 (89 %) | 9/9 (100 %) |
| test_D | 9 | 5/9 (56 %) | 9/9 (100 %) |
| test_E | 7 | 6/7 (86 %) | 7/7 (100 %) |
| test_F | 7 | 6/7 (86 %) | 7/7 (100 %) |
| test_G | 7 | 5/7 (71 %) | 6/7 (86 %) |
| test_H | 32 | 18/32 (56 %) | 26/32 (81 %) |
| Gemini confidence high | 102 | 78/102 (76 %) | 94/102 (92 %) |
| Gemini confidence medium | 42 | 22/42 (52 %) | 35/42 (83 %) |

## Disagreements to check against the source thread (15: no accepted part in Gemini's top 3)

| Review id | Case | Label (primary) | Gemini top 3 | Confidence | Decision after checking |
|---|---|---|---|---|---|
| Q011 | test_H H64 | host_computer | firmware_config_macros hotend_heater hotend_thermistor | medium || keep: thread confirms webcam on the host |
| Q020 | test_H H58 | host_computer | power_supply umbilical_wiring controller_board | medium || keep: thread confirms faulty Pi (swap fixed it) |
| Q039 | test_H H62 | firmware_config_macros | power_supply dc_power_wiring mains_power_input | high || keep: thread confirms PID tuned with fan off |
| Q041 | test_B C24 | controller_board | z_endstop firmware_config_macros | medium || keep (constructed): sensorless-homing DIAG jumper; Gemini's z_endstop is the wrong axis |
| Q059 | test_A R07 | extruder_motor | xy_pulleys_idlers xy_belts toolhead | medium || keep: real case, accepted parts unchanged |
| Q078 | test_B R16 | x_linear_rail | xy_belts xy_pulleys_idlers xy_motors_drivers | high || keep: real case |
| Q084 | test_B R21 | umbilical_wiring | x_linear_rail xy_belts xy_pulleys_idlers | high || keep: real case |
| Q085 | test_A R12 | slicer_settings | x_linear_rail y_linear_rails xy_belts | medium || keep: real case |
| Q098 | test_A R09 | xy_motors_drivers | firmware_config_macros | high || keep; firmware_config_macros is a plausible alternative (StallGuard setting), note only |
| Q100 | test_G H36 | extruder_gears_guidler | heatbreak_ptfe hotend_fan slicer_settings | high || keep: thread confirms faulty tension-screw insert |
| Q103 | test_H H48 | firmware_config_macros | y_linear_rails xy_pulleys_idlers toolhead | medium || keep: thread confirms StallGuard sensitivity |
| Q105 | test_H H67 | power_supply | umbilical_wiring dc_power_wiring controller_board | high || keep: thread confirms failing Pi 5 V supply |
| Q135 | test_H H57 | slicer_settings | firmware_config_macros umbilical_wiring controller_board | medium || keep: thread confirms Cura bridging fan setting |
| Q138 | test_A R10 | x_linear_rail | bed_plate_carrier z_rails z_motor_leadscrew | high || keep: real case |
| Q141 | practice P13 | bed_plate_carrier | z_motor_leadscrew z_rails | high || keep: thread confirms bed bowing |

## Reading

- Agreement that counts accepted alternatives: Gemini's first choice is an accepted part in 100/144 (69 %), top 3 in 129/144 (90 %);
  kappa with accepted alternatives counted as agreement = 0.68 (substantial). Strict kappa on the single primary part = 0.43 (moderate).
- Gemini saw only the first message. The real-case labels come from the fix confirmed later in the thread, so a disagreement mostly
  shows that the first message is ambiguous, not that the label is wrong. All 15 disagreements were checked against the recorded cause
  and source: 0 labels changed (13 have a confirmed fix in the thread; 2 constructed/real cases have plausible alternatives, noted).
- Held-out only (101): Gemini first choice accepted 69/101 (68 %), top 3 91/101 (90 %). This is higher than the symptom graph (53 %)
  and arm R 32B (55 %). Gemini is a large cloud model that may have seen these public threads in training; it is a reference, not an arm
  under the thesis constraints (free, local, offline). Report it honestly as a ceiling for first-message diagnosis by a frontier model.
