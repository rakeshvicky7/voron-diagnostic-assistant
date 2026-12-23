# One-check test: nemotron_ultra (model nvidia/nemotron-3-ultra-550b-a55b)

H2 answered 43 of 43 cases (all wrong first with report + facts in H1).

| Subset | n | Exact first with check | Accepted first | Exact top 3 | Kept the H1 first answer |
|---|---|---|---|---|---|
| all | 43 | 28 | 40 | 37 | 10 |
| configuration | 8 | 4 | 7 | 6 | 2 |
| electrical | 12 | 8 | 10 | 10 | 2 |
| mechanical | 16 | 13 | 16 | 15 | 2 |
| observation | 1 | 1 | 1 | 1 | 0 |
| software | 3 | 2 | 3 | 2 | 1 |
| thermal | 3 | 0 | 3 | 3 | 3 |

Exact first, H1 0/43 -> H2 28/43 (gained 28, lost 0; exact McNemar p = 7.45e-09).

Still wrong with the check (id, type: labelled -> answer):

- H07 (configuration): firmware_config_macros -> xy_motors_drivers
- H11 (electrical): hotend_fan -> umbilical_wiring
- H14 (mechanical): extruder_gears_guidler -> extruder_motor
- H22 (configuration): firmware_config_macros -> z_motor_leadscrew
- H24 (configuration): firmware_config_macros -> z_motor_leadscrew
- H25 (thermal): heatbreak_ptfe -> hotend_fan
- H44 (thermal): filament_material -> hotend_fan
- H47 (mechanical): xy_pulleys_idlers -> xy_belts
- H51 (thermal): heatbreak_ptfe -> hotend_fan
- H53 (mechanical): xy_pulleys_idlers -> firmware_config_macros
- H59 (software): slicer_settings -> xy_motors_drivers
- H64 (electrical): host_computer -> controller_board
- H65 (electrical): umbilical_wiring -> extruder_motor
- R20 (configuration): xy_motors_drivers -> firmware_config_macros
- R27 (electrical): power_supply -> dc_power_wiring

## Control: misleading check (H3), 43 cases

| Subset | n | Follows the misleading target first | Target in top 3 | Keeps its H1 first answer | Exact first | Accepted first |
|---|---|---|---|---|---|---|
| all | 43 | 26 | 35 | 10 | 3 | 14 |
| configuration | 8 | 3 | 6 | 3 | 1 | 5 |
| electrical | 12 | 7 | 9 | 2 | 2 | 3 |
| mechanical | 16 | 12 | 14 | 2 | 0 | 3 |
| observation | 1 | 0 | 1 | 1 | 0 | 1 |
| software | 3 | 2 | 2 | 1 | 0 | 1 |
| thermal | 3 | 2 | 3 | 1 | 0 | 1 |

Of the 28 cases solved by the true check, 17 also follow the misleading check (the model goes with whichever check it is given).
