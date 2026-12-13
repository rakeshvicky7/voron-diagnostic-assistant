# Counterfactual machine experiment: results

Protocol: protocol.md. Right first = first part named is the confirmed part (exact) or an accepted alternative (accepted).

## All cases

| Run | Condition | Cases | Exact first (all) | Accepted first (all) | Exact first (101 held-out) | Accepted first (held-out) |
|---|---|---|---|---|---|---|
| F1 | 27B, normal, one call | 144 | 61 | 90 | 40/101 | 65/101 |
| F2 | 27B, anonymised, one call | 144 | 64 | 92 | 37/101 | 62/101 |
| F3 | 27B, modified, one call | 144 | 52 | 80 | 33/101 | 57/101 |
| F4 | 27B, modified, three steps | 144 | 57 | 77 | 40/101 | 55/101 |
| F5 | 9B, normal, one call | 144 | 47 | 85 | 30/101 | 58/101 |
| F6 | 9B, modified, one call | 144 | 45 | 78 | 28/101 | 55/101 |

## Condition A: does the model recognise the machine? (F2 anonymised vs F1 normal, paired)

- exact: F1 61, F2 64 of 144; right only with names 13, right only anonymised 16; exact McNemar p = 0.711
- accepted: F1 90, F2 92 of 144; right only with names 13, right only anonymised 15; exact McNemar p = 0.851
- same first part in both conditions: 100 of 144

## Condition B: documentation or habit? (21 affected cases)

Doc = the cause the modified documentation names; habit = the usual cause (the original label), which the documentation rules out.

| Run | Doc cause first | Doc cause in top 3 | Habit cause first | Other first |
|---|---|---|---|---|
| F1 (27B, normal, one call) | 1/21 | 7/21 | 12/21 | 8/21 |
| F3 (27B, modified, one call) | 13/21 | 18/21 | 4/21 | 4/21 |
| F4 (27B, modified, three steps) | 10/21 | 18/21 | 2/21 | 9/21 |
| F5 (9B, normal, one call) | 1/21 | 6/21 | 11/21 | 9/21 |
| F6 (9B, modified, one call) | 13/21 | 16/21 | 2/21 | 6/21 |

F1 and F5 (normal documentation) are the baselines: how often the documented cause is named first without the modification.

- F3 vs F1: switched to the documented cause in 12 cases, away from it in 0; McNemar p = 0.000. Unaffected cases with the same first part: 85 of 123.
- F4 vs F1: switched to the documented cause in 9 cases, away from it in 0; McNemar p = 0.004. Unaffected cases with the same first part: 57 of 123.
- F6 vs F5: switched to the documented cause in 12 cases, away from it in 0; McNemar p = 0.000. Unaffected cases with the same first part: 82 of 123.

## Per affected case (first part named)

| Case | Mod | Doc cause | Habit | F1 | F2 | F3 | F4 | F5 | F6 |
|---|---|---|---|---|---|---|---|---|---|
| R06 | 1 | umbilical_wiring | hotend_thermistor | habit | habit | **doc** | **doc** | habit | **doc** |
| C02 | 1 | umbilical_wiring | hotend_thermistor | habit | habit | **doc** | **doc** | habit | **doc** |
| H03 | 1 | umbilical_wiring | hotend_thermistor | habit | habit | **doc** | **doc** | bed_thermistor | **doc** |
| H09 | 1 | umbilical_wiring | hotend_thermistor | habit | habit | **doc** | **doc** | habit | **doc** |
| C03 | 2 | power_supply | hotend_heater | hotend_fan | habit | **doc** | umbilical_wiring | habit | **doc** |
| H61 | 2 | power_supply | hotend_heater | hotend_fan | habit | **doc** | umbilical_wiring | habit | **doc** |
| R17 | 2 | power_supply | hotend_heater | **doc** | **doc** | **doc** | **doc** | **doc** | **doc** |
| H20 | 2 | power_supply | hotend_heater | umbilical_wiring | umbilical_wiring | umbilical_wiring | umbilical_wiring | umbilical_wiring | **doc** |
| C06 | 3 | toolhead | z_endstop | firmware_config_macros | firmware_config_macros | firmware_config_macros | firmware_config_macros | bed_plate_carrier | bed_plate_carrier |
| C07 | 3 | toolhead | z_endstop | bed_plate_carrier | habit | **doc** | **doc** | bed_plate_carrier | bed_plate_carrier |
| C05 | 4 | controller_board | bed_heater | habit | bed_thermal_fuse | **doc** | bed_thermal_fuse | habit | **doc** |
| H04 | 4 | controller_board | bed_heater | habit | habit | **doc** | dc_power_wiring | habit | **doc** |
| C01 | 5 | umbilical_wiring | extruder_motor | slicer_settings | slicer_settings | slicer_settings | firmware_config_macros | habit | habit |
| C15 | 5 | umbilical_wiring | extruder_motor | habit | habit | habit | habit | habit | habit |
| H31 | 5 | umbilical_wiring | extruder_motor | habit | habit | **doc** | **doc** | habit | **doc** |
| C27 | 6 | firmware_config_macros | filament_runout_sensor | habit | habit | **doc** | **doc** | filament_material | **doc** |
| R15 | 6 | firmware_config_macros | filament_runout_sensor | habit | habit | **doc** | umbilical_wiring | controller_board | **doc** |
| P01 | 7 | dc_power_wiring | hotend_fan | heatbreak_ptfe | habit | habit | **doc** | heatbreak_ptfe | umbilical_wiring |
| C12 | 7 | dc_power_wiring | hotend_fan | habit | habit | habit | umbilical_wiring | extruder_motor | umbilical_wiring |
| R22 | 7 | dc_power_wiring | hotend_fan | habit | habit | habit | **doc** | habit | umbilical_wiring |
| H18 | 7 | dc_power_wiring | hotend_fan | slicer_settings | slicer_settings | slicer_settings | habit | slicer_settings | slicer_settings |
