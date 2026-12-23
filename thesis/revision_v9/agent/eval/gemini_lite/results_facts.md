# Thread-facts test: gemini_lite (model gemini-3.5-flash-lite)

H1 answered 85 of 86 cases with facts; paired with G1 on 85. Leak screen flags 4 cases: H08 H44 R25 R28

| Subset | n | Exact first: report → + facts | Accepted first | Exact top 3 |
|---|---|---|---|---|
| all with facts | 85 | 38 → 35 (+6/−9, p = 0.607) | 56 → 54 (+6/−8, p = 0.791) | 53 → 55 (+7/−5, p = 0.774) |
| held-out (excl. test_H) | 53 | 24 → 25 (+5/−4, p = 1.000) | 38 → 38 (+5/−5, p = 1.000) | 34 → 37 (+4/−1, p = 0.375) |
| test_H | 32 | 14 → 10 (+1/−5, p = 0.219) | 18 → 16 (+1/−3, p = 0.625) | 19 → 18 (+3/−4, p = 1.000) |
| Qwen miss coded missing information | 24 | 3 → 3 (+1/−1, p = 1.000) | 11 → 10 (+3/−4, p = 1.000) | 9 → 11 (+3/−1, p = 0.625) |
| evidence status M | 24 | 3 → 3 (+1/−1, p = 1.000) | 11 → 10 (+3/−4, p = 1.000) | 9 → 11 (+3/−1, p = 0.625) |
| evidence status E | 8 | 3 → 4 (+1/−0, p = 1.000) | 5 → 5 (+0/−0, p = 1.000) | 5 → 6 (+1/−0, p = 1.000) |
| leak screen removed | 82 | 36 → 33 (+6/−9, p = 0.607) | 53 → 51 (+6/−8, p = 0.791) | 51 → 53 (+7/−5, p = 0.774) |

Still wrong first with the facts: 50 cases. Part ranked first instead (id: labelled → answer):

H05: extruder_gears_guidler → firmware_config_macros, H07: firmware_config_macros → y_linear_rails, H09: hotend_thermistor → umbilical_wiring, H11: hotend_fan → hotend_heater, H12: bed_thermal_fuse → bed_heater, H14: extruder_gears_guidler → extruder_motor, H15: xy_belts → xy_motors_drivers, H16: firmware_config_macros → xy_motors_drivers, H17: host_computer → controller_board, H19: z_rails → z_motor_leadscrew, H20: hotend_heater → umbilical_wiring, H22: firmware_config_macros → z_motor_leadscrew, H23: x_linear_rail → toolhead, H24: firmware_config_macros → z_motor_leadscrew, H25: heatbreak_ptfe → hotend_fan, H28: nozzle → slicer_settings, H29: firmware_config_macros → hotend_thermistor, H30: xy_pulleys_idlers → xy_belts, H32: firmware_config_macros → dc_power_wiring, H39: nozzle → heatbreak_ptfe, H40: mains_power_input → power_supply, H41: firmware_config_macros → xy_pulleys_idlers, H42: power_supply → controller_board, H43: slicer_settings → firmware_config_macros, H44: filament_material → hotend_fan, H45: firmware_config_macros → extruder_motor, H46: dc_power_wiring → controller_board, H47: xy_pulleys_idlers → firmware_config_macros, H48: firmware_config_macros → xy_motors_drivers, H49: firmware_config_macros → xy_belts, H51: heatbreak_ptfe → hotend_fan, H53: xy_pulleys_idlers → firmware_config_macros, H54: extruder_gears_guidler → xy_belts, H56: firmware_config_macros → xy_belts, H57: slicer_settings → host_computer, H59: slicer_settings → xy_pulleys_idlers, H61: hotend_heater → umbilical_wiring, H62: firmware_config_macros → power_supply, H64: host_computer → controller_board, H66: controller_board → xy_motors_drivers, H67: power_supply → controller_board, H69: part_cooling_fan → umbilical_wiring, R16: x_linear_rail → xy_belts, R17: hotend_heater → umbilical_wiring, R19: slicer_settings → xy_motors_drivers, R20: xy_motors_drivers → xy_belts, R21: umbilical_wiring → xy_belts, R23: z_motor_leadscrew → z_rails, R26: firmware_config_macros → xy_motors_drivers, R27: power_supply → xy_motors_drivers
