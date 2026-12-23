# Virtual printer: validation

Design values used: 38, of which 25 come from the documents and 13 are general engineering values (GEN).

## 1. Healthy printer (30 runs)

Abnormal answers: endstop_push=No, it is firm (30), fuse_state=About 0 ohm (closed) (30), bed_push=No, it is firm (30), cold_reading=Matches room temperature (30), z_by_hand=Smooth (30), z_no_screw=Slides freely (30), hand_push=Easy (30); engineering flags: 

## 2-4. Each part with a fault (40 runs, random severity 0.2-0.95)

| Part | Fault modes (runs) | Technician notices a problem | Cards agree | Engineering check names it | Most frequent abnormal answers |
|---|---|---|---|---|---|
| hotend_heater | - (40) | 100 % | 27 % | 100 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); stop_type=Klipper shows an error and shuts down |
| hotend_thermistor | - (40) | 100 % | 22 % | 100 % | fuse_state=About 0 ohm (closed); endstop_push=No, it is firm; bed_push=No, it is firm |
| nozzle | heavy clog (20); full clog (4); partial clog (16) | 100 % | 20 % | 60 % | motor_behaviour=Clicks / jumps back; fuse_state=About 0 ohm (closed); endstop_push=No, it is firm |
| heatbreak_ptfe | gap between PTFE and nozzle: plug forms (32); gap between PTFE and nozzle: leak (8) | 100 % | 19 % | 0 % | fuse_state=About 0 ohm (closed); endstop_push=No, it is firm; bed_push=No, it is firm |
| extruder_motor | weak motor / low current (30); open coil (10) | 100 % | 20 % | 25 % | fuse_state=About 0 ohm (closed); endstop_push=No, it is firm; bed_push=No, it is firm |
| extruder_gears_guidler | guidler too loose (20); worn or slipping drive gear (20) | 100 % | 17 % | 0 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); bed_push=No, it is firm |
| hotend_fan | - (40) | 100 % | 20 % | 0 % | motor_behaviour=Clicks / jumps back; fuse_state=About 0 ohm (closed); endstop_push=No, it is firm |
| part_cooling_fan | - (40) | 100 % | 22 % | 0 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); bed_push=No, it is firm |
| xy_motors_drivers | driver overheats, current drops (40) | 100 % | 22 % | 100 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); bed_push=No, it is firm |
| xy_belts | belts loose (24); belts unequal (16) | 100 % | 20 % | 100 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); bed_push=No, it is firm |
| xy_pulleys_idlers | loose pulley grub screw (20); worn idler bearing (20) | 100 % | 21 % | 20 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); bed_push=No, it is firm |
| x_linear_rail | dry or damaged X rail (40) | 100 % | 29 % | 0 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); bed_push=No, it is firm |
| y_linear_rails | dry or damaged Y rails (40) | 100 % | 28 % | 0 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); bed_push=No, it is firm |
| toolhead | loose toolhead parts (40) | 100 % | 16 % | 0 % | surface=Ringing / ghosting (ripples after corners); endstop_push=No, it is firm; fuse_state=About 0 ohm (closed) |
| z_motor_leadscrew | binding lead screw / nut (30); motor or coupler failed (10) | 100 % | 15 % | 88 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); bed_push=No, it is firm |
| z_rails | binding Z rails (40) | 100 % | 16 % | 0 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); z_no_screw=Still tight |
| z_endstop | switch mount loose (16); switch does not actuate (6); broken wire (NC reads triggered) (18) | 100 % | 16 % | 0 % | fuse_state=About 0 ohm (closed); bed_push=No, it is firm; cold_reading=Matches room temperature |
| bed_heater | - (40) | 100 % | 27 % | 100 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); bed_push=No, it is firm |
| bed_thermistor | - (40) | 100 % | 28 % | 0 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); bed_push=No, it is firm |
| bed_plate_carrier | plate loose / warped (18); bed not level (screws) (22) | 100 % | 12 % | 0 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); cold_reading=Matches room temperature |
| controller_board | - (40) | 100 % | 28 % | 62 % | endstop_push=No, it is firm; stop_type=The Pi stays on, but motors and heaters stop ('Lost communication' / MCU error); fuse_state=About 0 ohm (closed) |
| umbilical_wiring | broken strands in the toolhead cable (40) | 100 % | 35 % | 88 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); stop_type=Klipper shows an error and shuts down |
| power_supply | - (40) | 100 % | 33 % | 100 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); bed_push=No, it is firm |
| host_computer | - (40) | 100 % | 30 % | 0 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); stop_type=Klipper shows an error and shuts down |
| filament_runout_sensor | false runout triggers (40) | 100 % | 11 % | 0 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); bed_push=No, it is firm |
| firmware_config_macros | wrong Z position_endstop (12); wrong extruder rotation_distance (22); badly tuned PID (6) | 100 % | 14 % | 45 % | endstop_push=No, it is firm; fuse_state=About 0 ohm (closed); bed_push=No, it is firm |
| slicer_settings | speed / flow too high (22); nozzle temperature too low (18) | 100 % | 20 % | 55 % | motor_behaviour=Clicks / jumps back; fuse_state=About 0 ohm (closed); endstop_push=No, it is firm |
| filament_material | tangled spool (15); wet filament (19); thin / out-of-tolerance filament (6) | 100 % | 12 % | 0 % | fuse_state=About 0 ohm (closed); endstop_push=No, it is firm; bed_push=No, it is firm |
| mains_power_input | - (40) | 100 % | 26 % | 0 % | fuse_state=About 0 ohm (closed); endstop_push=No, it is firm; bed_push=No, it is firm |
| dc_power_wiring | - (40) | 100 % | 36 % | 0 % | endstop_push=No, it is firm; stop_type=The Pi stays on, but motors and heaters stop ('Lost communication' / MCU error); fuse_state=About 0 ohm (closed) |
| bed_thermal_fuse | - (40) | 100 % | 30 % | 0 % | endstop_push=No, it is firm; bed_push=No, it is firm; stop_type=Klipper shows an error and shuts down |

Mean detectability: 100 %. Mean agreement with the cards: 22 % (over parts with abnormal answers).

## Disagreements between the twin and the cards (most frequent)

The twin gives this answer for this faulty part, but the cards do not list the part for the answer.

| Faulty part | Answer | Runs |
|---|---|---|
| hotend_heater | endstop_push = No, it is firm | 40 |
| hotend_heater | fuse_state = About 0 ohm (closed) | 40 |
| hotend_heater | bed_push = No, it is firm | 40 |
| hotend_heater | cold_reading = Matches room temperature | 40 |
| hotend_heater | slow_test = Works at 2 mm/s | 40 |
| hotend_heater | z_by_hand = Smooth | 40 |
| hotend_heater | z_no_screw = Slides freely | 40 |
| hotend_heater | board_seen = Yes, it is listed | 40 |
| hotend_thermistor | fuse_state = About 0 ohm (closed) | 40 |
| hotend_thermistor | endstop_push = No, it is firm | 40 |
| hotend_thermistor | bed_push = No, it is firm | 40 |
| hotend_thermistor | z_by_hand = Smooth | 40 |
| hotend_thermistor | z_no_screw = Slides freely | 40 |
| nozzle | fuse_state = About 0 ohm (closed) | 40 |
| nozzle | endstop_push = No, it is firm | 40 |
| nozzle | bed_push = No, it is firm | 40 |
| nozzle | hand_push = Hard or impossible | 40 |
| nozzle | cold_reading = Matches room temperature | 40 |
| nozzle | z_by_hand = Smooth | 40 |
| nozzle | z_no_screw = Slides freely | 40 |
| heatbreak_ptfe | fuse_state = About 0 ohm (closed) | 40 |
| heatbreak_ptfe | endstop_push = No, it is firm | 40 |
| heatbreak_ptfe | bed_push = No, it is firm | 40 |
| heatbreak_ptfe | cold_reading = Matches room temperature | 40 |
| heatbreak_ptfe | z_by_hand = Smooth | 40 |