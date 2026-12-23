# New cases (collected after the failure model was frozen, 2026-12-21)
N01 MK4 heater-test-fails-with-silicon-sock-on-5-1-0-firmware | hotend_thermistor | H (TS replaced thermistor, test passes)
N02 Core One+ (from MK4S) intense-layershift-after-core-one-upgrade | xy_pulleys_idlers (X pulley grub screw) | H (TS) | 2026-03-04
N03 MK4 having-issues-with-first-benchy | xy_pulleys_idlers (X pulley set screw) | H (TS) | 2024-07-03
N04 Core One pre-assembled-unit-with-extreme-under-extrusion-problems | extruder_idler (main plate+idler replaced by bogie version) alt extruder_gearbox, heatbreak_heatsink | MH | 2025-10-21
EXCLUDED: layer-shifting-8 (no TS confirmation); printer-collision-problem (page not fetchable)
N05 Core One core-one-printhead-thermistor | hotend_thermistor (alt loveboard_toolhead_cable) | M (replaced, working not stated; thread [Solved]) | 2025-12-01
EXCLUDED: thermistor-problems-after-3-months (opening post names the failed part - rule 4); bed-temperature-but-not-thermistor (no replies); mintemp-error-and-changing-hotend-thermistor (no confirmation); newly-assembled-mk4s-x-homing (no part named); multiple-thermal-sensor-error (unidentified resistor, not mappable)
N06 MK4->MK4S upgraded-mk4-to-mk4s-but-slicing...printer-model-doesnt-match | firmware_configuration (printer type not changed) alt slicer_profile | H (TS) | date not stated
N07 MK3S+->MK4S error-on-mk4s-incompatible-gcode | firmware_configuration (printer type MK4 -> MK4S) alt slicer_profile | H (TS) | 2025-01-04
EXCLUDED: keep-getting-a-filament-stuck-message (TS no fix on page 1; fixes from other users); reason-for-core-one-rumbling (not confirmed); severe-layer-shifting-benchy-core-one (no fix); layer-shits (no fix)
N08 Core One latest-fw-upgrade-broke-core-one-load-sensor | loadcell (new loadcell+heatsink fixed it) alt heatbreak_heatsink | MH | 2026-04-15
N09 Core One kit z-axis-fails-due-to-loadcell | loadcell (support said loadcell bad; not yet replaced) | M | 2025-08-02
N10 MK4S display-not-working-on-mk4s | display_knob (new xLCD works) | H | 2026-01-12
EXCLUDED: loadcell-test-fail (no fix); mk4-error-13309 (no replies); 13309-...-while-cleaning-nozzle (no fix)
N11 MK4 (forum section; TS model not stated) lcd-going-black-and-flashing-white-occasionally-after-boot | display_knob (PE cable on LCD wrong orientation) alt wiring_connectors | M | 2023-11-28
N12 MK4 display-issue-2 | display_knob (display + new cable from support) | H | 2024-07-03
N13 Core One extruder-knocking-sound-prints-otherwise-fine | extruder_idler (PLA piece inside idler) alt extruder_gearbox, heatbreak_heatsink | H | 2025-06-08
N14 Core One noise-after-belt-tensioning-damaged-bearing | xy_motors (X motor replaced) alt xy_pulleys_idlers, xy_rods_bearings | MH | 2025-03-16
EXCLUDED: mk4-display-stopped-working-2 (no replies); screen-dead-bootloop (no fix)
N15 Core One+ kit new-c1kit-strange-clicking-rattle-noise-from-y-axis-stepper-area | xy_pulleys_idlers (idler pulley bearings rough; replaced) alt xy_motors | H | 2026-01-22
N16 MK4S kit print-fan-calibration-fails | print_fan (new fan, works) alt loveboard_toolhead_cable | H | 2024-10-17
EXCLUDED: core-one-clicking-while-purging (spacer hypothesis, unconfirmed); the-extruder-bumping (no fix); hotend-fan-keep-running-non-stop (no fix); mk4-kit-hotend-fan-failure (no fix)
N17 MK4 updating-mk4-firmware-to-6-1-2-seems-to-have-broken-wifi | firmware_configuration (SSID case wrong in prusa_printer_settings.ini) alt network_module | H (TS) | 2024-09-02
N18 Core One+ petg-filament-completely-immobilized-stuck-in-extruder | extruder_gearbox (filament jammed in drive gears, cleared) alt extruder_idler, nozzle | H (TS) | 2026-01-10
N19 Core One core-one-heatbed-failure | wiring_connectors (bed connectors upside down, one loosened) alt heatbed | MH | 2025-12-21
EXCLUDED: constant-clogging-2 (whole hotend replaced - cause not specific); incorrect-hotend-temperature-reading-159c (no fix); hotend-not-heating-pinout-main-cable (TS no fix); wifi-will-not-stay-connected (router WPA3 - not a printer part); wifi-not-work (extender - not a printer part); not-extruding / frequent clogs Core One L (other model)
N20 MK4 power-panic-mk4-with-psu-quick-release | wiring_connectors (bad crimp on power panic wire, re-terminated) alt psu | H | date not stated
N21 Core One kit filament-runout-faulty-filament-sensors-or-proper-behaviors | ptfe_filament_path (short PTFE tube pushed too far, blocks side-sensor lever) alt filament_sensor | MH | ~2025-10
N22 Core One kit out-of-filament-warning-not-working-on-core-one | ptfe_filament_path (Bowden into side sensor trimmed) alt filament_sensor | M | 2025-10-13
N23 MK4->MK4S mk4-mk4s-upgrade-now-nothing-but-problems | nozzle (thumbscrews loose, nozzle moving) alt loadcell | MH | date not stated
EXCLUDED: mk4s-no-output-from-power-supply (no fix); filament-sensor-test-failure (operator procedure, no faulty part)
N24 MK4S kit first-layer-is-too-low-mk4s | nozzle (seated low; pushed up, thumbscrews retightened) alt loadcell | H | ~2024-12-31
N25 MK4->MK4S mk4-to-mk4s-upgrade-problem-print-nozzle-is-higher-than-cooling-fan | print_fan (fan mount brackets not fully inserted) alt nozzle | H | 2025-07-19
EXCLUDED: potential-bug-after-filament-change (no fix); loose-fan-bolts (opening post states cause - rule 4); core-one-how-does-the-side-filament-sensor-work (no TS fix); side-filament-sensor-issue (no TS fix)
N26 MK4->MK4S y-axis-problem-after-upgrade-from-mk4-mk4s | xy_belts (Y belt holder installed wrong way) alt xy_pulleys_idlers | H (TS) | 2025-02-28  [read from search snippet: OP + TS fix visible]
N27 Core One kit the-chamber-fan-is-not-spinning | enclosure_chamber (chamber fan defective speed sensor; replaced) alt xbuddy_board | H (TS) | 2025-08-06 [snippet: OP + TS fix visible]
EXCLUDED: clicking-sound-from-mk4s-extruder-gear-found-broken-main-plate (title/opening post states cause - rule 4)
N28 MK4S factory-built-mk4s-extruder-clicking | extruder_gearbox (gear calibration skipped at setup; ran it) alt extruder_idler, nozzle | H (TS) | 2024-12-30
N29 MK4S kit preflight-check-gearbox-ticking-grinding-squeal | extruder_gearbox (PG assembly redone, greased) alt extruder_motor | MH | 2025-02-15
N30 Core One z-motor-rods-noisy-and-heavily-vibrating | z_motors_leadscrews (nut mounts / bearing parts realigned) alt z_frame_rods | MH | 2025-06-22
EXCLUDED: y-calibration-fails-but-printing-looks-fine (TS no fix); rear-stepper-z-not-moving-evenly (TS no fix); x-axis-movement-click (no replies)
EXCLUDED (batch 11, all no TS-confirmed fix): heatbed-low-temperature-mk4s-core-one-conversion; mk4-first-layer-trouble; first-layer-rippling-inconsistent-z-height; z-banding-issues-with-new-preassembled-core-one; ugly-walls; loadcell-passes-self-test-but-1st-level-prints-are-failing (also MK3S+ upgrade)
N31 Core One hot-end-fan-not-running-error | loveboard_toolhead_cable (new fan did nothing; new LoveBoard from Prusa cleared it) alt hotend_fan | H (TS relaying support part) | 2025-11-10
N32 MK4->MK4S mk4s-high-flow-nozzle-and-lack-of-power | hotend_heater (16.8 ohm, replaced by support) alt hotend_thermistor | H (TS) | 2024-11-10
N33 MK4->MK4S thermal-runaway-on-first-print-after-8-or-9-layers | slicer_profile (PETG part-fan 40% -> max 25%) alt print_fan | H (TS) | 2024-10-08
EXCLUDED: precision-homing-failed (TS fixed but did not say what); filament-stuck-in-feed-tube (opening post states where filament broke = cause, rule 4)
RE-CHECK N11 lcd-going-black...: the PE-cable fix was posted by ironfan72, not the topic starter -> EXCLUDED (rule: TS must confirm).
