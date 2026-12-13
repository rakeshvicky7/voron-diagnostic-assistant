# Discordant cases: weaker configuration right first, stronger configuration wrong (exact primary part)

Columns: case | confirmed part | weaker config first | stronger config first | relation of the stronger pick | evidence note (AI coder, where coded)

## Bayesian failure model (M5) vs Qwen3.5 27B three-step (M7), held-out

Cases 101; exact first: M5 28, M7 36; weaker-only 14, stronger-only 22.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| C21 | toolhead | toolhead | firmware_config_macros | accepted alternative | ghosting fits toolhead stiffness and input-shaper configuration (accepted) |
| C22 | firmware_config_macros | firmware_config_macros | extruder_motor | accepted alternative |  |
| R15 | filament_runout_sensor | filament_runout_sensor | umbilical_wiring | neighbour in same subsystem |  |
| R23 | z_motor_leadscrew | z_motor_leadscrew | xy_pulleys_idlers | neighbour in same subsystem |  |
| H05 | extruder_gears_guidler | extruder_gears_guidler | firmware_config_macros | drift to configuration |  |
| H07 | firmware_config_macros | firmware_config_macros | slicer_settings | neighbour in same subsystem | vibration and buzzing on Y with bad extrusion: configuration, slicer or mechanics fit |
| H12 | bed_thermal_fuse | bed_thermal_fuse | bed_heater | neighbour in same subsystem | bed not heating after working before fits thermal fuse and heater |
| H17 | host_computer | host_computer | controller_board | neighbour in same subsystem |  |
| H27 | host_computer | host_computer | power_supply | neighbour in same subsystem |  |
| H31 | extruder_motor | extruder_motor | umbilical_wiring | accepted alternative | driver shorted on new build fits motor and cable (accepted) |
| H36 | extruder_gears_guidler | extruder_gears_guidler | heatbreak_ptfe | other subsystem |  |
| H37 | filament_material | filament_material | hotend_fan | other subsystem | hand-extruded line starts thick then thins -> filament diameter, not the hotend fan |
| H38 | host_computer | host_computer | power_supply | neighbour in same subsystem |  |
| H68 | part_cooling_fan | part_cooling_fan | controller_board | drift to upstream electrical | part fan controlled one time in ten fits fan, cable and board |

## Qwen 2.5 32B vs Qwen3.5 27B, three-step, held-out

Cases 101; exact first: Q32B 34, M7 36; weaker-only 11, stronger-only 13.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| C21 | toolhead | toolhead | firmware_config_macros | accepted alternative | ghosting fits toolhead stiffness and input-shaper configuration (accepted) |
| C27 | filament_runout_sensor | filament_runout_sensor | umbilical_wiring | neighbour in same subsystem |  |
| R23 | z_motor_leadscrew | z_motor_leadscrew | xy_pulleys_idlers | neighbour in same subsystem |  |
| H18 | hotend_fan | hotend_fan | heatbreak_ptfe | accepted alternative | gaps on long layers after replacing hotend parts fit hotend fan and heatbreak (accepted) |
| H27 | host_computer | host_computer | power_supply | neighbour in same subsystem |  |
| H29 | firmware_config_macros | firmware_config_macros | hotend_thermistor | accepted alternative | cold reading 15 C high fits configuration (sensor type) and thermistor (accepted) |
| H31 | extruder_motor | extruder_motor | umbilical_wiring | accepted alternative | driver shorted on new build fits motor and cable (accepted) |
| H38 | host_computer | host_computer | power_supply | neighbour in same subsystem |  |
| H41 | firmware_config_macros | firmware_config_macros | xy_belts | other subsystem | progressive lean with belts checked fits configuration and belts |
| H60 | heatbreak_ptfe | heatbreak_ptfe | hotend_fan | neighbour in same subsystem | hotend fan already replaced, clogs on retraction -> heatbreak/PTFE, not the fan |
| H66 | controller_board | controller_board | firmware_config_macros | accepted alternative |  |

## Qwen3.5 27B vs Qwen 2.5 32B (reverse), held-out

Cases 101; exact first: M7 36, Q32B 34; weaker-only 13, stronger-only 11.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| C23 | firmware_config_macros | firmware_config_macros | hotend_thermistor | accepted alternative |  |
| R16 | x_linear_rail | x_linear_rail | xy_belts | neighbour in same subsystem |  |
| R26 | firmware_config_macros | firmware_config_macros | z_endstop | other subsystem |  |
| R27 | power_supply | power_supply | firmware_config_macros | drift to configuration |  |
| H04 | bed_heater | bed_heater | controller_board | accepted alternative |  |
| H10 | part_cooling_fan | part_cooling_fan | firmware_config_macros | drift to configuration |  |
| H30 | xy_pulleys_idlers | xy_pulleys_idlers | xy_belts | accepted alternative |  |
| H33 | bed_plate_carrier | bed_plate_carrier | z_motor_leadscrew | neighbour in same subsystem |  |
| H34 | dc_power_wiring | dc_power_wiring | xy_motors_drivers | other subsystem |  |
| H35 | nozzle | nozzle | hotend_fan | neighbour in same subsystem |  |
| H48 | firmware_config_macros | firmware_config_macros | xy_belts | other subsystem |  |
| H52 | xy_belts | xy_belts | x_linear_rail | neighbour in same subsystem |  |
| H70 | host_computer | host_computer | controller_board | neighbour in same subsystem |  |

## Three-step vs single call (Qwen3.5 27B), held-out

Cases 101; exact first: M7 36, Q27_1call 40; weaker-only 11, stronger-only 15.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| C23 | firmware_config_macros | firmware_config_macros | hotend_thermistor | accepted alternative |  |
| R16 | x_linear_rail | x_linear_rail | xy_belts | neighbour in same subsystem |  |
| R27 | power_supply | power_supply | xy_motors_drivers | other subsystem |  |
| H10 | part_cooling_fan | part_cooling_fan | umbilical_wiring | drift to upstream electrical |  |
| H26 | umbilical_wiring | umbilical_wiring | xy_belts | other subsystem |  |
| H30 | xy_pulleys_idlers | xy_pulleys_idlers | xy_belts | accepted alternative |  |
| H34 | dc_power_wiring | dc_power_wiring | umbilical_wiring | neighbour in same subsystem |  |
| H42 | power_supply | power_supply | dc_power_wiring | accepted alternative |  |
| H45 | firmware_config_macros | firmware_config_macros | extruder_motor | accepted alternative |  |
| H48 | firmware_config_macros | firmware_config_macros | xy_belts | other subsystem |  |
| H63 | umbilical_wiring | umbilical_wiring | hotend_fan | other subsystem |  |

## Single call vs three-step (reverse), held-out

Cases 101; exact first: Q27_1call 40, M7 36; weaker-only 15, stronger-only 11.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| C16 | z_motor_leadscrew | z_motor_leadscrew | firmware_config_macros | drift to configuration | bed moving the wrong way fits Z direction in the configuration and motor wiring |
| C19 | hotend_thermistor | hotend_thermistor | firmware_config_macros | accepted alternative | config error on the extruder sensor: thermistor type or configuration; label close to an a |
| C27 | filament_runout_sensor | filament_runout_sensor | umbilical_wiring | neighbour in same subsystem |  |
| R15 | filament_runout_sensor | filament_runout_sensor | umbilical_wiring | neighbour in same subsystem |  |
| R22 | hotend_fan | hotend_fan | hotend_thermistor | neighbour in same subsystem |  |
| R23 | z_motor_leadscrew | z_motor_leadscrew | xy_pulleys_idlers | neighbour in same subsystem |  |
| H21 | umbilical_wiring | umbilical_wiring | hotend_fan | other subsystem |  |
| H25 | heatbreak_ptfe | heatbreak_ptfe | hotend_fan | accepted alternative | clog after 1-2 h fits heatbreak and hotend fan (accepted) |
| H27 | host_computer | host_computer | power_supply | neighbour in same subsystem |  |
| H31 | extruder_motor | extruder_motor | umbilical_wiring | accepted alternative | driver shorted on new build fits motor and cable (accepted) |
| H36 | extruder_gears_guidler | extruder_gears_guidler | heatbreak_ptfe | other subsystem |  |
| H38 | host_computer | host_computer | power_supply | neighbour in same subsystem |  |
| H60 | heatbreak_ptfe | heatbreak_ptfe | hotend_fan | neighbour in same subsystem | hotend fan already replaced, clogs on retraction -> heatbreak/PTFE, not the fan |
| H66 | controller_board | controller_board | firmware_config_macros | accepted alternative |  |
| H71 | extruder_gears_guidler | extruder_gears_guidler | None | no answer |  |

## M7 vs M7 + simulated log

Cases 101; exact first: M7 36, M7+log 47; weaker-only 11, stronger-only 22.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| C23 | firmware_config_macros | firmware_config_macros | umbilical_wiring | drift to upstream electrical |  |
| H03 | hotend_thermistor | hotend_thermistor | umbilical_wiring | accepted alternative |  |
| H08 | y_linear_rails | y_linear_rails | xy_belts | neighbour in same subsystem |  |
| H10 | part_cooling_fan | part_cooling_fan | umbilical_wiring | drift to upstream electrical |  |
| H34 | dc_power_wiring | dc_power_wiring | umbilical_wiring | neighbour in same subsystem |  |
| H40 | mains_power_input | mains_power_input | umbilical_wiring | neighbour in same subsystem |  |
| H42 | power_supply | power_supply | dc_power_wiring | accepted alternative |  |
| H45 | firmware_config_macros | firmware_config_macros | extruder_motor | accepted alternative |  |
| H50 | xy_motors_drivers | xy_motors_drivers | xy_belts | neighbour in same subsystem |  |
| H58 | host_computer | host_computer | umbilical_wiring | neighbour in same subsystem |  |
| H63 | umbilical_wiring | umbilical_wiring | hotend_thermistor | accepted alternative |  |

## M7 vs M7 + retrieved cases

Cases 101; exact first: M7 36, M7+hist 46; weaker-only 9, stronger-only 19.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| R16 | x_linear_rail | x_linear_rail | xy_belts | neighbour in same subsystem |  |
| R26 | firmware_config_macros | firmware_config_macros | xy_belts | other subsystem |  |
| R27 | power_supply | power_supply | umbilical_wiring | neighbour in same subsystem |  |
| H02 | umbilical_wiring | umbilical_wiring | hotend_heater | accepted alternative |  |
| H10 | part_cooling_fan | part_cooling_fan | umbilical_wiring | drift to upstream electrical |  |
| H34 | dc_power_wiring | dc_power_wiring | umbilical_wiring | neighbour in same subsystem |  |
| H35 | nozzle | nozzle | heatbreak_ptfe | accepted alternative |  |
| H42 | power_supply | power_supply | dc_power_wiring | accepted alternative |  |
| H48 | firmware_config_macros | firmware_config_macros | xy_belts | other subsystem |  |

## Qwen3.5 27B vs Gemini Flash Lite (single call, 144)

Cases 144; exact first: Q27_1call 61, Gem 74; weaker-only 7, stronger-only 20.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| C16 | z_motor_leadscrew | z_motor_leadscrew | z_endstop | other subsystem | bed moving the wrong way fits Z direction in the configuration and motor wiring |
| C19 | hotend_thermistor | hotend_thermistor | firmware_config_macros | accepted alternative | config error on the extruder sensor: thermistor type or configuration; label close to an a |
| H04 | bed_heater | bed_heater | firmware_config_macros | drift to configuration |  |
| H21 | umbilical_wiring | umbilical_wiring | hotend_thermistor | accepted alternative |  |
| H25 | heatbreak_ptfe | heatbreak_ptfe | hotend_fan | accepted alternative | clog after 1-2 h fits heatbreak and hotend fan (accepted) |
| H43 | slicer_settings | slicer_settings | nozzle | other subsystem |  |
| H66 | controller_board | controller_board | xy_motors_drivers | other subsystem |  |

## Gemini vs Qwen3.5 27B (reverse)

Cases 144; exact first: Gem 74, Q27_1call 61; weaker-only 20, stronger-only 7.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| P01 | hotend_fan | hotend_fan | heatbreak_ptfe | neighbour in same subsystem | swollen filament end and random-time stops -> heat creep (hotend fan), not the motor |
| R01 | xy_motors_drivers | xy_motors_drivers | firmware_config_macros | drift to configuration | sideways jump on homing fits drivers and StallGuard configuration |
| R08 | part_cooling_fan | part_cooling_fan | umbilical_wiring | drift to upstream electrical | part fans stop and restart fit fan, cable and supply |
| R09 | xy_motors_drivers | xy_motors_drivers | firmware_config_macros | drift to configuration | home set wherever the head is fits driver/diag and configuration |
| R11 | umbilical_wiring | umbilical_wiring | hotend_thermistor | accepted alternative | temperature spikes fit cable and thermistor (accepted) |
| C03 | hotend_heater | hotend_heater | hotend_fan | neighbour in same subsystem |  |
| C07 | z_endstop | z_endstop | bed_plate_carrier | other subsystem | first-layer height changing fits a loose endstop and a loose bed equally |
| C21 | toolhead | toolhead | xy_belts | neighbour in same subsystem | ghosting fits toolhead stiffness and input-shaper configuration (accepted) |
| H05 | extruder_gears_guidler | extruder_gears_guidler | firmware_config_macros | drift to configuration |  |
| H10 | part_cooling_fan | part_cooling_fan | umbilical_wiring | drift to upstream electrical |  |
| H18 | hotend_fan | hotend_fan | slicer_settings | drift to configuration | gaps on long layers after replacing hotend parts fit hotend fan and heatbreak (accepted) |
| H26 | umbilical_wiring | umbilical_wiring | xy_belts | other subsystem |  |
| H37 | filament_material | filament_material | hotend_fan | other subsystem | hand-extruded line starts thick then thins -> filament diameter, not the hotend fan |
| H45 | firmware_config_macros | firmware_config_macros | extruder_motor | accepted alternative |  |
| H48 | firmware_config_macros | firmware_config_macros | xy_belts | other subsystem |  |
| H49 | firmware_config_macros | firmware_config_macros | xy_belts | other subsystem | wrong homing with correct STEPPER_BUZZ fits configuration and belt routing |
| H55 | firmware_config_macros | firmware_config_macros | umbilical_wiring | accepted alternative |  |
| H63 | umbilical_wiring | umbilical_wiring | hotend_fan | other subsystem |  |
| H65 | umbilical_wiring | umbilical_wiring | extruder_motor | accepted alternative | clicking after hotend reassembly that changes when moved -> cable, not seating |
| H69 | part_cooling_fan | part_cooling_fan | umbilical_wiring | drift to upstream electrical |  |

## Nemotron vs Gemini (144)

Cases 144; exact first: Nem 61, Gem 74; weaker-only 9, stronger-only 22.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| P10 | xy_pulleys_idlers | xy_pulleys_idlers | xy_belts | accepted alternative | scraping with belt not running straight fits pulley/idler and belt (accepted) |
| C23 | firmware_config_macros | firmware_config_macros | hotend_thermistor | accepted alternative |  |
| R16 | x_linear_rail | x_linear_rail | xy_belts | neighbour in same subsystem |  |
| H04 | bed_heater | bed_heater | firmware_config_macros | drift to configuration |  |
| H34 | dc_power_wiring | dc_power_wiring | xy_motors_drivers | other subsystem |  |
| H43 | slicer_settings | slicer_settings | nozzle | other subsystem |  |
| H56 | firmware_config_macros | firmware_config_macros | xy_belts | other subsystem | X grinds while each motor works alone fits configuration and belt routing |
| H61 | hotend_heater | hotend_heater | umbilical_wiring | drift to upstream electrical | heater error at the same point in a file fits heater and cable (accepted) |
| H66 | controller_board | controller_board | xy_motors_drivers | other subsystem |  |

## Gemini vs Nemotron (reverse)

Cases 144; exact first: Gem 74, Nem 61; weaker-only 22, stronger-only 9.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| P01 | hotend_fan | hotend_fan | heatbreak_ptfe | neighbour in same subsystem | swollen filament end and random-time stops -> heat creep (hotend fan), not the motor |
| P02 | umbilical_wiring | umbilical_wiring | hotend_thermistor | accepted alternative | temperature spikes fit cable and thermistor (accepted) |
| P05 | host_computer | host_computer | controller_board | neighbour in same subsystem | Pi and Klipper freezing fit host computer and supply |
| P06 | umbilical_wiring | umbilical_wiring | hotend_thermistor | accepted alternative |  |
| P08 | filament_material | filament_material | z_motor_leadscrew | other subsystem | weak layers at one height fit filament and several hotend causes |
| R01 | xy_motors_drivers | xy_motors_drivers | firmware_config_macros | drift to configuration | sideways jump on homing fits drivers and StallGuard configuration |
| R09 | xy_motors_drivers | xy_motors_drivers | firmware_config_macros | drift to configuration | home set wherever the head is fits driver/diag and configuration |
| R11 | umbilical_wiring | umbilical_wiring | hotend_thermistor | accepted alternative | temperature spikes fit cable and thermistor (accepted) |
| R14 | umbilical_wiring | umbilical_wiring | part_cooling_fan | accepted alternative |  |
| R23 | z_motor_leadscrew | z_motor_leadscrew | z_endstop | other subsystem |  |
| H02 | umbilical_wiring | umbilical_wiring | hotend_heater | accepted alternative |  |
| H05 | extruder_gears_guidler | extruder_gears_guidler | extruder_motor | accepted alternative |  |
| H10 | part_cooling_fan | part_cooling_fan | umbilical_wiring | drift to upstream electrical |  |
| H18 | hotend_fan | hotend_fan | slicer_settings | drift to configuration | gaps on long layers after replacing hotend parts fit hotend fan and heatbreak (accepted) |
| H36 | extruder_gears_guidler | extruder_gears_guidler | slicer_settings | drift to configuration |  |
| H37 | filament_material | filament_material | heatbreak_ptfe | other subsystem | hand-extruded line starts thick then thins -> filament diameter, not the hotend fan |
| H38 | host_computer | host_computer | controller_board | neighbour in same subsystem |  |
| H45 | firmware_config_macros | firmware_config_macros | extruder_motor | accepted alternative |  |
| H52 | xy_belts | xy_belts | xy_pulleys_idlers | accepted alternative |  |
| H65 | umbilical_wiring | umbilical_wiring | extruder_motor | accepted alternative | clicking after hotend reassembly that changes when moved -> cable, not seating |
| H70 | host_computer | host_computer | controller_board | neighbour in same subsystem |  |
| H71 | extruder_gears_guidler | extruder_gears_guidler | extruder_motor | neighbour in same subsystem |  |

## Nemotron initial vs + owner observations (86)

Cases 86; exact first: Nem 31, Nem_det 43; weaker-only 3, stronger-only 15.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| R16 | x_linear_rail | x_linear_rail | umbilical_wiring | drift to upstream electrical |  |
| H43 | slicer_settings | slicer_settings | firmware_config_macros | neighbour in same subsystem |  |
| H63 | umbilical_wiring | umbilical_wiring | hotend_heater | other subsystem |  |

## Gemini initial vs + owner observations (85)

Cases 85; exact first: Gem 38, Gem_det 35; weaker-only 9, stronger-only 6.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| R23 | z_motor_leadscrew | z_motor_leadscrew | z_rails | accepted alternative |  |
| R26 | firmware_config_macros | firmware_config_macros | xy_motors_drivers | accepted alternative |  |
| H09 | hotend_thermistor | hotend_thermistor | umbilical_wiring | drift to upstream electrical |  |
| H49 | firmware_config_macros | firmware_config_macros | xy_belts | other subsystem | wrong homing with correct STEPPER_BUZZ fits configuration and belt routing |
| H69 | part_cooling_fan | part_cooling_fan | umbilical_wiring | drift to upstream electrical |  |
| H05 | extruder_gears_guidler | extruder_gears_guidler | firmware_config_macros | drift to configuration |  |
| H40 | mains_power_input | mains_power_input | power_supply | accepted alternative |  |
| H45 | firmware_config_macros | firmware_config_macros | extruder_motor | accepted alternative |  |
| H48 | firmware_config_macros | firmware_config_macros | xy_motors_drivers | accepted alternative |  |

## Qwen3.5 9B vs 27B (dev 43)

Cases 43; exact first: 9B 19, ref27 22; weaker-only 6, stronger-only 9.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| P07 | firmware_config_macros | firmware_config_macros | z_endstop | accepted alternative |  |
| P11 | xy_pulleys_idlers | xy_pulleys_idlers | xy_belts | accepted alternative | belt rubbing at a drive corner fits idler alignment and belt (accepted) |
| P13 | bed_plate_carrier | bed_plate_carrier | z_motor_leadscrew | neighbour in same subsystem | regular wave in layer height fits bed carrier and lead screw |
| R14 | umbilical_wiring | umbilical_wiring | firmware_config_macros | drift to configuration |  |
| C05 | bed_heater | bed_heater | bed_thermistor | neighbour in same subsystem | prints come loose -> bed is really cold, so the heater, not the reading (thermistor), is a |
| C14 | extruder_gears_guidler | extruder_gears_guidler | hotend_fan | other subsystem | warm enclosure fits heat creep; bite marks fit the gears |

## Qwen3.5 35B-A3B vs 27B (dev 43)

Cases 43; exact first: 35B 16, ref27 22; weaker-only 3, stronger-only 9.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| P07 | firmware_config_macros | firmware_config_macros | z_endstop | accepted alternative |  |
| R14 | umbilical_wiring | umbilical_wiring | firmware_config_macros | drift to configuration |  |
| C05 | bed_heater | bed_heater | bed_thermistor | neighbour in same subsystem | prints come loose -> bed is really cold, so the heater, not the reading (thermistor), is a |

## Single call vs three-step (dev 43)

Cases 43; exact first: 1call_dev 21, ref27 22; weaker-only 5, stronger-only 6.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| P06 | umbilical_wiring | umbilical_wiring | hotend_thermistor | accepted alternative |  |
| P07 | firmware_config_macros | firmware_config_macros | z_endstop | accepted alternative |  |
| P08 | filament_material | filament_material | z_motor_leadscrew | other subsystem | weak layers at one height fit filament and several hotend causes |
| R14 | umbilical_wiring | umbilical_wiring | firmware_config_macros | drift to configuration |  |
| C05 | bed_heater | bed_heater | bed_thermistor | neighbour in same subsystem | prints come loose -> bed is really cold, so the heater, not the reading (thermistor), is a |

## Without pack vs with pack (dev 43)

Cases 43; exact first: nopack 19, ref27 22; weaker-only 3, stronger-only 6.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| P06 | umbilical_wiring | umbilical_wiring | hotend_thermistor | accepted alternative |  |
| P07 | firmware_config_macros | firmware_config_macros | z_endstop | accepted alternative |  |
| R14 | umbilical_wiring | umbilical_wiring | firmware_config_macros | drift to configuration |  |

## Evidence labels vs reference (dev 43)

Cases 43; exact first: evid 19, ref27 22; weaker-only 6, stronger-only 9.

| Case | Confirmed | Weaker first | Stronger first | Relation | Evidence note |
|---|---|---|---|---|---|
| P03 | umbilical_wiring | umbilical_wiring | y_linear_rails | other subsystem | under-extrusion only at the front of the bed -> position-dependent cable fault |
| P06 | umbilical_wiring | umbilical_wiring | hotend_thermistor | accepted alternative |  |
| P08 | filament_material | filament_material | z_motor_leadscrew | other subsystem | weak layers at one height fit filament and several hotend causes |
| C05 | bed_heater | bed_heater | bed_thermistor | neighbour in same subsystem | prints come loose -> bed is really cold, so the heater, not the reading (thermistor), is a |
| C07 | z_endstop | z_endstop | bed_plate_carrier | other subsystem | first-layer height changing fits a loose endstop and a loose bed equally |
| C14 | extruder_gears_guidler | extruder_gears_guidler | hotend_fan | other subsystem | warm enclosure fits heat creep; bite marks fit the gears |

