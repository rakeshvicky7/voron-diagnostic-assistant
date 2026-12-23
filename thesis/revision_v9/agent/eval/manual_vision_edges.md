# Connections read from the manual pictures (vision model) vs the hand-made links

Result files: 1 connection tables, 328 rows (0 unreadable), 0 value rows.

| Reference set | Links in reference | Found directly | Share | Found directly or via one sub-part | Share |
|---|---|---|---|---|---|
| Hand-made failure-graph edges | 27 | 14 | 52 % | 21 | 78 % |
| Hand-made card links | 28 | 17 | 61 % | 22 | 79 % |
| Automatic config edges (electrical) | 10 | 10 | 100 % | 10 | 100 % |
| All reference links | 38 | 25 | 66 % | 32 | 84 % |

Links between the project's parts found in the pictures but NOT in the reference: **10** (check them by hand in eval/manual_vision_new_links.csv).

Reference links missed (not found directly or via a sub-part):

- controller_board - umbilical_wiring
- extruder_gears_guidler - heatbreak_ptfe
- extruder_motor - umbilical_wiring
- host_computer - power_supply
- nozzle - part_cooling_fan
- z_endstop - z_motor_leadscrew

Rows involving 'frame' or other components (not in the part list):

- frame: 32
- other:hotend: 11
- other:x_carriage: 9
- other:bed_cable_chain: 7
- other:x_extrusion: 7
- other:display: 7
- other:xy_joint_left: 6
- other:xy_joint_right: 6
- other:bed_mount: 5
- other:deck_panel: 5
- other:b_extrusions: 5
- other:a_drive_mount: 5
- other:b_drive_mount: 5
- other:leadscrew_nut: 5
- other:reverse_bowden_tube: 5
- other:board_mount: 5
- other:tophat: 5
- other:rubber_feet: 4
- other:build_plate: 4
- other:electronics_panel: 4
- other:controller_fan: 4
- other:c_extrusions: 3
- other:h_extrusions: 3
- other:front_idler_mounts: 3
- other:extruder_motor_plate: 3

## Check of the new links (Claude, against the cited pages; to be spot-checked by RR)

All 10 new links are correct connections shown in the manual: the bed thermal fuse in series with the bed heater
(p.149), the 24 V wiring and the runout sensor to the controller board (p.206, 209), the guidler, extruder motor, both
fans and the umbilical mounted on the toolhead (p.156-188), and the mains inlet feeding the power supply (p.202-205);
the last one was missing from the hand-made graph although mains_power_input is one of the 31 parts.

Of the 6 missed reference links, 4 are functional relations that an assembly drawing does not show as a joint
(guidler feeds filament to the heatbreak, part fan cools the nozzle area, Z endstop references the Z motor, the
umbilical carries the extruder-motor wires), and 1 shows the hand-made graph may be less accurate than the manual:
the reference says the power supply powers the Raspberry Pi, while the V0.2 wiring page (p.209) shows the Pi powered
from the controller board.
