# Per-case coverage table for the 40 held-out cases that M5 did not cover (Chapter 6, Must-fix 1)

Coverage (Section 6.2): the confirmed component has a failure mode that explains, with p >= 0.5, a symptom M5 **recognised** in the report.
For each uncovered case, the report was compared with every symptom linked (p >= 0.5) to the confirmed component's failure modes.
Coding by one AI coder (Claude), post hoc, after all results were known; **RR should check it.** Categories:
- **B link present, not recognised**: the report clearly describes a linked symptom, but M5's matcher did not recognise it.
- **? borderline**: a linked symptom is arguably described.
- **A no link**: the report describes nothing the pack links to the confirmed component.

Automatic check: lowering the matcher's coverage threshold from 0.62 to 0.5 or lower recognises a linked symptom in 7 of the 40 (R25, H13, H32, H40, H44, H51, H63); 5 of these 7 are coded B, R25 borderline, and H32 is a false match of the relaxed matcher (coded A).

| Case | Set | Confirmed component | Category | Linked symptom described | M5 first | M7 first | M7 top 3 |
|---|---|---|---|---|---|---|---|
| C19 | test_B | hotend_thermistor | A | – |  |  | yes |
| C20 | test_B | hotend_heater | A | – |  |  |  |
| C22 | test_B | firmware_config_macros | A | – | yes |  |  |
| C23 | test_B | firmware_config_macros | A | – | yes | yes | yes |
| C24 | test_B | controller_board | A | – |  |  |  |
| C25 | test_B | heatbreak_ptfe | B | leak_top (plastic leaks near top of hotend) |  | yes | yes |
| C27 | test_B | filament_runout_sensor | B | runout_false (pauses with filament loaded) |  |  | yes |
| R16 | test_B | x_linear_rail | A | – |  | yes | yes |
| R19 | test_B | slicer_settings | A | – |  |  |  |
| R20 | test_B | xy_motors_drivers | ? | homing_jump? (head crashes into frame) |  |  |  |
| R21 | test_B | umbilical_wiring | A | – |  |  |  |
| R22 | test_B | hotend_fan | A | – |  |  |  |
| R25 | test_B | z_rails | ? | z_bind? (motor turns, bed does not move) |  |  | yes |
| R29 | test_B | extruder_gears_guidler | B | grinding_fil (filament slides, no teeth marks) |  | yes | yes |
| R30 | test_B | host_computer | A | – |  |  |  |
| H01 | test_C | umbilical_wiring | A | – |  |  | yes |
| H07 | test_C | firmware_config_macros | A | – | yes |  |  |
| H11 | test_D | hotend_fan | A | – |  |  |  |
| H13 | test_D | extruder_gears_guidler | B | grinding_fil (gears have no grip, will not feed) |  | yes | yes |
| H14 | test_D | extruder_gears_guidler | ? | under_extrusion? (stops extruding intermittently) |  |  | yes |
| H18 | test_D | hotend_fan | A | – |  |  |  |
| H19 | test_E | z_rails | A | – |  |  | yes |
| H29 | test_F | firmware_config_macros | A | – |  |  | yes |
| H32 | test_F | firmware_config_macros | A | – (the relaxed matcher's hit, 'mcu: Unable to connect', is a false match: the report has no such message) |  |  |  |
| H33 | test_G | bed_plate_carrier | ? | fl_varies? (bed mesh changes print to print) | yes | yes | yes |
| H34 | test_G | dc_power_wiring | A | – |  | yes | yes |
| H40 | test_H | mains_power_input | B | psu_led_off, stays_dead (PSU green LED off, 0 V) |  | yes | yes |
| H41 | test_H | firmware_config_macros | A | – |  |  |  |
| H44 | test_H | filament_material | B | stops_midprint, under_extrusion (sticks after 20-30 min) |  |  |  |
| H45 | test_H | firmware_config_macros | B | after_cfg_change (new printer.cfg after board swap) |  | yes | yes |
| H46 | test_H | dc_power_wiring | A | – |  |  |  |
| H49 | test_H | firmware_config_macros | ? | since_build? (first build), homing_jump? (homes diagonally) |  |  | yes |
| H51 | test_H | heatbreak_ptfe | B | stops_midprint, after_maintenance (fails late; started after toolhead change) |  |  | yes |
| H54 | test_H | extruder_gears_guidler | A | – |  |  |  |
| H57 | test_H | slicer_settings | A | – |  |  |  |
| H59 | test_H | slicer_settings | A | – |  |  |  |
| H60 | test_H | heatbreak_ptfe | ? | hard_push/clicking? (clogging on retraction) |  |  | yes |
| H62 | test_H | firmware_config_macros | A | – |  |  |  |
| H63 | test_H | umbilical_wiring | B | hot_spikes (sharp short dips in temperature graph) |  | yes | yes |
| H64 | test_H | host_computer | A | – |  |  |  |

## Summary

| Category | n | M5 first | M7 first | M7 top 3 | Gemini first |
|---|---|---|---|---|---|
| B link present, not recognised | 9 | 0 | 6 | 8 | 7 |
| ? borderline | 6 | 1 | 1 | 5 | 3 |
| A no link in the pack | 25 | 3 | 3 | 7 | 2 |
| All uncovered | 40 | 4 | 10 | 20 | 12 |

## Coverage by case set

| Set | n | Covered | M5 first | M5 top 3 |
|---|---|---|---|---|
| Development (practice + test_A) | 43 | 35 (81%) | 20 | 35 |
| test_B (Study 1 cases, known when M5 was built) | 30 | 15 (50%) | 8 | 17 |
| New (test_C to test_H) | 71 | 46 (65%) | 20 | 40 |
| All held-out | 101 | 61 (60%) | 28 | 57 |

Fisher exact, development vs held-out coverage: p = 0.020; hardware faults only (32/38 vs 52/80): p = 0.049 (post hoc).

Configuration and slicer faults: 12 of the 40 uncovered cases; 10 of these 12 are coded A (H45 B, H49 borderline).
