# Candidate label disagreements (>=60% of independent configurations, at least 3, agree on one part outside the accepted set)

| Case | Label | Accepted | Consensus pick | Agreement | Blind Gemini labeller | AI evidence code | Report (start) |
|---|---|---|---|---|---|---|---|
| P13 | bed_plate_carrier | bed_plate_carrier | z_motor_leadscrew | 5/6 | z_motor_leadscrew | M | My prints have a regular wobble in the layer height, a repeating wave on the walls. |
| R01 | xy_motors_drivers | xy_motors_drivers | firmware_config_macros | 4/6 | xy_belts | M | When homing X or Y the toolhead reaches the end but sometimes jumps once sideways before stopping; worse at higher acceleration. |
| R07 | extruder_motor | extruder_gears_guidler extruder_motor | toolhead | 4/6 | xy_pulleys_idlers | K | Loud knocking noise each time the toolhead changes direction; prints look fine. |
| R09 | xy_motors_drivers | xy_motors_drivers | firmware_config_macros | 5/6 | firmware_config_macros | M | After restart the printer treats wherever the toolhead is as the home position. |
| R10 | x_linear_rail | toolhead x_linear_rail | bed_plate_carrier | 3/5 | bed_plate_carrier | E | First layer has a band of bad squish along X near the front; alternate lines differ in height. |
| C06 | z_endstop | z_endstop | firmware_config_macros | 6/6 | z_endstop | M | First layer is laid down from too high and does not stick anywhere on the bed. |
| C07 | z_endstop | z_endstop | bed_plate_carrier | 4/6 | bed_plate_carrier | M | First layer height changes from print to print without any setting change. |
| C14 | extruder_gears_guidler | extruder_gears_guidler extruder_motor | hotend_fan | 5/6 | extruder_gears_guidler | M | Under-extrusion starts after the enclosure gets warm; filament shows little bite marks. |
| C24 | controller_board | controller_board xy_motors_drivers | firmware_config_macros | 4/6 | z_endstop | M | On homing X the toolhead hits the end and keeps grinding without stopping. |
| R16 | x_linear_rail | x_linear_rail y_linear_rails | xy_belts | 4/6 | xy_belts | - | Strong ghosting on prints that input shaping cannot remove; the Y resonance chart shows a large spike that looks like it belongs to X. |
| R17 | hotend_heater | hotend_heater umbilical_wiring | power_supply | 4/6 | hotend_heater | M | Sometimes when the hotend starts heating the whole power supply switches off and the printer restarts. |
| R20 | xy_motors_drivers | firmware_config_macros xy_motors_drivers | xy_belts | 5/6 | xy_belts | M | When homing or jogging one axis the other axis also moves; prints come out skewed and the head crashes into the frame. |
| H12 | bed_thermal_fuse | bed_thermal_fuse | bed_heater | 5/6 | bed_thermal_fuse | M | I started warming up for a print today and found that the bed wasn't heating. It worked before. |
| H15 | xy_belts | xy_belts xy_pulleys_idlers | xy_motors_drivers | 4/6 | xy_pulleys_idlers | M | Severe and continuous layer shift in +x and +y after a couple of layers. It can start on the 2nd or the 15th layer, and once it starts it keeps drifting. I can  |
| H17 | host_computer | host_computer | controller_board | 4/6 | umbilical_wiring | - | I get random 'Timeout with MCU mcu', sometimes after a couple of minutes, sometimes after 24 hours, mostly in the middle of prints but once in standby. I tried  |
| H22 | firmware_config_macros | controller_board firmware_config_macros | z_motor_leadscrew | 6/6 | z_motor_leadscrew | E | The lead screw for the Z axis is not moving during homing. X and Y work fine. The Z motor only goes into hold at the end of the homing and does not buzz in the  |
| H23 | x_linear_rail | x_linear_rail | bed_plate_carrier | 4/6 | x_linear_rail | E | My first layer is irregular in a band that runs across X near the front of the bed. In that band every other line is squished well and every other line bulges u |
| H41 | firmware_config_macros | controller_board firmware_config_macros | xy_belts | 4/6 | host_computer | M | Some prints come out crooked, leaning toward +X and -Y more and more as they get taller, while other prints of the same part are perfectly straight. A/B belt te |
