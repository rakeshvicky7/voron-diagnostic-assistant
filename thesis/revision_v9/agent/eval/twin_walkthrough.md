# Twin-based diagnosis on the 10 walkthrough cards (ideal technician reports)

Cards coded into the twin's observation vocabulary (evaluation/walkthrough_twin_obs.json) before the run; diagnosis by
src/twin/diagnose.py (likelihood over simulated runs, no word matching). Answer key locked before (evaluation/walkthrough_key.lock).

| Card | Fault (key) | Twin rank | Twin top 3 (posterior) | Symptom graph rank (walkthrough) |
|---|---|---|---|---|
| W01 | umbilical_wiring | 1 | umbilical 0.62, hotend thermistor 0.37, z endstop 0.01 | 1 |
| W02 | part_cooling_fan | 1 | part fan 0.97 | 1 |
| W03 | xy_pulleys_idlers | 3 | XY motors 0.32, belts 0.25, pulleys 0.24 | 1 |
| W04 | hotend_fan | 1 | hotend fan 0.86, heatbreak 0.09 | 1 |
| W05 | z_endstop | 4 | config 0.31, bed plate 0.26, Z rails 0.10 | 1 |
| W06 | filament_material | 1 | filament 0.97 | 1 |
| W07 | bed_thermal_fuse | 1 | thermal fuse 0.97, bed heater 0.03 | 1 |
| W08 | firmware_config_macros | 1 | config 0.96 (extruded 80 of 100 mm) | not in top 3 |
| W09 | host_computer | 1 | host 0.33, z endstop 0.17 | 1 |
| W10 | extruder_gears_guidler | 2 | nozzle 0.57, gears/guidler 0.27 | 1 |

Twin: 7/10 right first, 9/10 top 3. Symptom graph: 9/10 right first, 9/10 top 3.
The twin solved the configuration fault the graph missed (W08), from a measurement (80 of 100 mm extruded after a printer.cfg
edit). Its misses are fidelity gaps: the pulley-mark test is not in its vocabulary (W03); a loose endstop mount does not
make the first layer change from print to print in the twin (W05); a loose guidler does not produce 'gears turn but the
filament does not move' strongly enough (W10). Caveat: the author wrote the cards and coded them; fixing these gaps now
would tune the twin to these 10 cards.
