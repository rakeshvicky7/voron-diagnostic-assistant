# Thread-facts test: nemotron_ultra (model nvidia/nemotron-3-ultra-550b-a55b)

H1 answered 86 of 86 cases with facts; paired with G1 on 86. Leak screen flags 4 cases: H08 H44 R25 R28

| Subset | n | Exact first: report → + facts | Accepted first | Exact top 3 |
|---|---|---|---|---|
| all with facts | 86 | 31 → 43 (+15/−3, p = 0.008) | 57 → 65 (+12/−4, p = 0.077) | 64 → 69 (+9/−4, p = 0.267) |
| held-out (excl. test_H) | 54 | 18 → 27 (+10/−1, p = 0.012) | 35 → 40 (+7/−2, p = 0.180) | 41 → 43 (+6/−4, p = 0.754) |
| test_H | 32 | 13 → 16 (+5/−2, p = 0.453) | 22 → 25 (+5/−2, p = 0.453) | 23 → 26 (+3/−0, p = 0.250) |
| Qwen miss coded missing information | 25 | 4 → 8 (+4/−0, p = 0.125) | 14 → 19 (+5/−0, p = 0.062) | 16 → 16 (+1/−1, p = 1.000) |
| evidence status M | 25 | 4 → 8 (+4/−0, p = 0.125) | 14 → 19 (+5/−0, p = 0.062) | 16 → 16 (+1/−1, p = 1.000) |
| evidence status E | 8 | 1 → 2 (+1/−0, p = 1.000) | 4 → 4 (+0/−0, p = 1.000) | 4 → 7 (+4/−1, p = 0.375) |
| leak screen removed | 82 | 29 → 41 (+15/−3, p = 0.008) | 53 → 61 (+12/−4, p = 0.077) | 60 → 65 (+9/−4, p = 0.267) |

Still wrong first with the facts: 43 cases. Part ranked first instead (id: labelled → answer):

H05: extruder_gears_guidler → umbilical_wiring, H07: firmware_config_macros → y_linear_rails, H11: hotend_fan → umbilical_wiring, H12: bed_thermal_fuse → bed_heater, H14: extruder_gears_guidler → extruder_motor, H15: xy_belts → xy_motors_drivers, H16: firmware_config_macros → xy_motors_drivers, H17: host_computer → controller_board, H19: z_rails → z_endstop, H20: hotend_heater → umbilical_wiring, H22: firmware_config_macros → z_motor_leadscrew, H23: x_linear_rail → toolhead, H24: firmware_config_macros → z_endstop, H25: heatbreak_ptfe → hotend_fan, H28: nozzle → slicer_settings, H29: firmware_config_macros → hotend_thermistor, H32: firmware_config_macros → bed_heater, H36: extruder_gears_guidler → slicer_settings, H37: filament_material → heatbreak_ptfe, H42: power_supply → dc_power_wiring, H43: slicer_settings → firmware_config_macros, H44: filament_material → hotend_fan, H46: dc_power_wiring → umbilical_wiring, H47: xy_pulleys_idlers → firmware_config_macros, H51: heatbreak_ptfe → hotend_fan, H52: xy_belts → xy_pulleys_idlers, H53: xy_pulleys_idlers → firmware_config_macros, H54: extruder_gears_guidler → xy_pulleys_idlers, H57: slicer_settings → part_cooling_fan, H59: slicer_settings → xy_motors_drivers, H62: firmware_config_macros → hotend_heater, H63: umbilical_wiring → hotend_heater, H64: host_computer → firmware_config_macros, H65: umbilical_wiring → extruder_motor, H71: extruder_gears_guidler → extruder_motor, R16: x_linear_rail → umbilical_wiring, R17: hotend_heater → umbilical_wiring, R19: slicer_settings → xy_motors_drivers, R20: xy_motors_drivers → firmware_config_macros, R21: umbilical_wiring → xy_motors_drivers, R25: z_rails → z_motor_leadscrew, R27: power_supply → controller_board, R30: host_computer → umbilical_wiring
