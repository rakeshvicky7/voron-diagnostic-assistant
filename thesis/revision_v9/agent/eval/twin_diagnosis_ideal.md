# Twin-based diagnosis under ideal conditions (the twin is the machine)

186 test printers (31 parts x 6, seeds and severities not used in the fault library). Ceiling of the method, not a real-case test.

| Information | Right first | Top 3 |
|---|---|---|
| A Full observation (all answers + all measurements) | 186/186 (100 %) | 186/186 (100 %) |
| B Report only (abnormal observations a technician notices, no measurements) | 167/186 (90 %) | 186/186 (100 %) |
| C Report + up to 5 checks chosen by the twin | 185/186 (99 %) | 186/186 (100 %) |

Mean checks asked in C: 3.4. Mean abnormal observations in the report: 6.0.

## Per part (right first: A / B / C, out of 6)

| Part | A | B | C | Most frequent wrong first answer in C |
|---|---|---|---|---|
| hotend_heater | 6 | 6 | 6 |  |
| hotend_thermistor | 6 | 6 | 6 |  |
| nozzle | 6 | 6 | 6 |  |
| heatbreak_ptfe | 6 | 6 | 6 |  |
| extruder_motor | 6 | 4 | 6 |  |
| extruder_gears_guidler | 6 | 6 | 6 |  |
| hotend_fan | 6 | 0 | 6 |  |
| part_cooling_fan | 6 | 6 | 6 |  |
| xy_motors_drivers | 6 | 6 | 6 |  |
| xy_belts | 6 | 6 | 6 |  |
| xy_pulleys_idlers | 6 | 6 | 6 |  |
| x_linear_rail | 6 | 6 | 6 |  |
| y_linear_rails | 6 | 6 | 6 |  |
| toolhead | 6 | 3 | 6 |  |
| z_motor_leadscrew | 6 | 3 | 6 |  |
| z_rails | 6 | 6 | 6 |  |
| z_endstop | 6 | 6 | 5 | healthy |
| bed_heater | 6 | 2 | 6 |  |
| bed_thermistor | 6 | 6 | 6 |  |
| bed_plate_carrier | 6 | 6 | 6 |  |
| controller_board | 6 | 6 | 6 |  |
| umbilical_wiring | 6 | 6 | 6 |  |
| power_supply | 6 | 6 | 6 |  |
| host_computer | 6 | 5 | 6 |  |
| filament_runout_sensor | 6 | 6 | 6 |  |
| firmware_config_macros | 6 | 6 | 6 |  |
| slicer_settings | 6 | 6 | 6 |  |
| filament_material | 6 | 6 | 6 |  |
| mains_power_input | 6 | 6 | 6 |  |
| dc_power_wiring | 6 | 6 | 6 |  |
| bed_thermal_fuse | 6 | 6 | 6 |  |
