| Case | Nemotron candidates | Confirmed | 1st selected check (type) | Right first after 1 / 3 checks |
|---|---|---|---|---|
| H05 | umbilical_wiring, extruder_motor, extruder_gears_guidler | extruder_gears_guidler | Do the extruder gears turn but the filament does not move (chewed, ground filament)? (look) | yes / yes |
| H07 | y_linear_rails, xy_pulleys_idlers, xy_motors_drivers | firmware_config_macros (not a candidate) | Does the shift go only along Y (front-back)? (look) | no / no |
| H11 | umbilical_wiring, hotend_thermistor, hotend_heater | hotend_fan (not a candidate) | Does the temperature problem appear or get worse when the toolhead moves or you move its cable? (test) | no / no |
| H12 | bed_heater, bed_thermal_fuse, bed_thermistor | bed_thermal_fuse | Does the bed temperature reading jump or show nonsense? (screen) | no / yes |
| H14 | extruder_motor, extruder_gears_guidler, hotend_fan | extruder_gears_guidler | Do the extruder gears turn but the filament does not move (chewed, ground filament)? (look) | yes / yes |
| H15 | xy_motors_drivers, umbilical_wiring, xy_pulleys_idlers | xy_belts (not a candidate) | Does the temperature problem appear or get worse when the toolhead moves or you move its cable? (test) | no / no |
| H16 | xy_motors_drivers, xy_pulleys_idlers, xy_belts | firmware_config_macros (not a candidate) | Is there a loud click, thump or bang from the motion system? (listen) | no / no |
| H17 | controller_board, host_computer, dc_power_wiring | host_computer | Does the web interface (Mainsail/Fluidd) stop loading or freeze? (screen) | yes / yes |
| H19 | z_endstop, z_motor_leadscrew, firmware_config_macros | z_rails (not a candidate) | When Z homes, does the bed crash or not stop? (look) | no / no |
| H20 | umbilical_wiring, hotend_heater, dc_power_wiring | hotend_heater | Does the temperature problem appear or get worse when the toolhead moves or you move its cable? (test) | yes / yes |
| H22 | z_motor_leadscrew, firmware_config_macros, controller_board | firmware_config_macros | Does Klipper show 'Lost communication with MCU' (the Pi stays on but motors and heaters stop)? (screen) | no / no |
| H23 | toolhead, x_linear_rail, y_linear_rails | x_linear_rail | Are there ripples/ghosting after corners? (look) | yes / yes |
| H24 | z_endstop, z_motor_leadscrew, z_rails | firmware_config_macros (not a candidate) | With the motor off, does the bed feel tight or uneven when moved by hand in Z? (feel) | no / no |
| H25 | hotend_fan, heatbreak_ptfe, slicer_settings | heatbreak_ptfe | When you pull the filament out, is the end swollen or a blob of soft plastic stuck above the nozzle? (look) | no / no |
| H28 | slicer_settings, nozzle, heatbreak_ptfe | nozzle | With the extruder idler opened and the hotend hot, is it hard to push filament through by hand? (test) | yes / yes |
| H29 | hotend_thermistor, firmware_config_macros, umbilical_wiring | firmware_config_macros | Does Klipper show 'Lost communication with MCU' (the Pi stays on but motors and heaters stop)? (screen) | no / no |
| H32 | bed_heater, bed_plate_carrier, bed_thermistor | firmware_config_macros (not a candidate) | Does the bed temperature reading jump or show nonsense? (screen) | no / no |
| H36 | slicer_settings, extruder_gears_guidler, filament_material | extruder_gears_guidler | Is the spool tangled, hard to pull, or does the filament path snag? (look) | no / no |
| H37 | heatbreak_ptfe, nozzle, filament_material | filament_material | Does no plastic come out at all? (look) | no / yes |
| H42 | dc_power_wiring, controller_board, power_supply | power_supply | Does the board reset when you gently tug the 24 V wires at the board? (test) | no / yes |
| H43 | firmware_config_macros, extruder_motor, slicer_settings | slicer_settings | Does the extruder click, knock or jump back? (listen) | no / no |
| H44 | hotend_fan, filament_material, heatbreak_ptfe | filament_material | Is the hotend (heatsink) fan not spinning, or spinning slowly, while the hotend is hot? (look) | yes / yes |
| H46 | umbilical_wiring, controller_board, dc_power_wiring | dc_power_wiring | Does Klipper say 'mcu: Unable to connect' at start? (screen) | no / yes |
| H47 | firmware_config_macros, xy_belts, xy_pulleys_idlers | xy_pulleys_idlers | Do layers shift sideways partway up the print? (look) | yes / yes |
| H51 | hotend_fan, umbilical_wiring, slicer_settings | heatbreak_ptfe (not a candidate) | Does extrusion start fine and then stop after some minutes, while the head keeps moving? (look) | no / no |
| H52 | xy_pulleys_idlers, xy_belts, xy_motors_drivers | xy_belts | Is there a grinding or scraping noise when the head moves? (listen) | yes / no |
| H53 | firmware_config_macros, xy_motors_drivers, xy_pulleys_idlers | xy_pulleys_idlers | Do layers shift sideways partway up the print? (look) | no / no |
| H54 | xy_pulleys_idlers, xy_belts, y_linear_rails | extruder_gears_guidler (not a candidate) | With motors off, does the gantry feel rough, tight or notchy in Y? (feel) | no / no |
| H57 | part_cooling_fan, umbilical_wiring, firmware_config_macros | slicer_settings (not a candidate) | Does the temperature problem appear or get worse when the toolhead moves or you move its cable? (test) | no / no |
| H59 | xy_motors_drivers, x_linear_rail, y_linear_rails | slicer_settings (not a candidate) | With motors off, does the head feel rough, tight or notchy in X? (feel) | no / no |
| H62 | hotend_heater, slicer_settings, umbilical_wiring | firmware_config_macros (not a candidate) | Does the temperature problem appear or get worse when the toolhead moves or you move its cable? (test) | no / no |
| H63 | hotend_heater, hotend_thermistor, umbilical_wiring | umbilical_wiring | Does the temperature problem appear or get worse when the toolhead moves or you move its cable? (test) | yes / yes |
| H64 | firmware_config_macros, hotend_heater, hotend_thermistor | host_computer (not a candidate) | Does the hotend temperature drop when the part cooling fan turns on? (screen) | no / no |
| H65 | extruder_motor, umbilical_wiring, firmware_config_macros | umbilical_wiring | Does a toolhead fan stutter or stop and start? (look) | no / yes |
| H71 | extruder_motor, extruder_gears_guidler, umbilical_wiring | extruder_gears_guidler | Do the extruder gears turn but the filament does not move (chewed, ground filament)? (look) | yes / yes |
| R16 | umbilical_wiring, xy_belts, toolhead | x_linear_rail (not a candidate) | Does the temperature problem appear or get worse when the toolhead moves or you move its cable? (test) | no / no |
| R17 | umbilical_wiring, dc_power_wiring, hotend_heater | hotend_heater | Does the board reset when you gently tug the 24 V wires at the board? (test) | no / yes |
| R19 | xy_motors_drivers, xy_belts, xy_pulleys_idlers | slicer_settings (not a candidate) | Mark the A/B pulleys and motor shafts with a pen. After a print, have the marks moved apart? (test) | no / no |
| R20 | firmware_config_macros, xy_pulleys_idlers, xy_belts | xy_motors_drivers (not a candidate) | Do layers shift sideways partway up the print? (look) | no / no |
| R21 | xy_motors_drivers, x_linear_rail, xy_belts | umbilical_wiring (not a candidate) | With motors off, does the head feel rough, tight or notchy in X? (feel) | no / no |
| R25 | z_motor_leadscrew, z_endstop, z_rails | z_rails | With the motor off, does the bed feel tight or uneven when moved by hand in Z? (feel) | yes / yes |
| R27 | controller_board, dc_power_wiring, power_supply | power_supply | Does the board reset when you gently tug the 24 V wires at the board? (test) | no / no |
| R30 | umbilical_wiring, host_computer, firmware_config_macros | host_computer | Does the web interface (Mainsail/Fluidd) stop loading or freeze? (screen) | yes / yes |