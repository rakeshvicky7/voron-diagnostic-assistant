# Real klippy.log test: results

Cases: 8 (locked, sha256 77a9f3f0c2a9). Symptom graph only. Protocol: protocol.md.

| Condition | First (lenient) | Top 3 (lenient) | First (strict) |
|---|---|---|---|
| First message alone | 3/8 | 5/8 | 2/8 |
| + real log (messages, primary) | 3/8 | 4/8 | 2/8 |
| + real log (with temperature curves, secondary) | 3/8 | 5/8 | 2/8 |

- primary, lenient first place: log fixes 0, log breaks 0; exact McNemar p = 1.000; difference +0.0 pts (95 % CI -8.1 to +8.1).
- primary, strict first place: log fixes 0, log breaks 0; exact McNemar p = 1.000; difference +0.0 pts (95 % CI -16.2 to +16.2).
- secondary, lenient first place: log fixes 0, log breaks 0; exact McNemar p = 1.000; difference +0.0 pts (95 % CI -8.1 to +8.1).
- secondary, strict first place: log fixes 0, log breaks 0; exact McNemar p = 1.000; difference +0.0 pts (95 % CI -16.2 to +16.2).

Logs that gave at least one positive symptom: 4/8. Logs that added a positive symptom the first message did not already give: 0/8.

| Case | Primary | Without (rank) | With log (rank) | New symptoms from log |
|---|---|---|---|---|
| K26231 | firmware_config_macros | controller_board power_supply firmware_config_macros (3) | controller_board filament_material mains_power_input (None) | - |
| K25996 | firmware_config_macros | firmware_config_macros controller_board toolhead (1) | firmware_config_macros controller_board toolhead (1) | - |
| K26095 | controller_board | host_computer controller_board umbilical_wiring (2) | host_computer controller_board umbilical_wiring (2) | - |
| K5329 | hotend_thermistor | hotend_heater power_supply bed_thermal_fuse (1) | hotend_heater bed_thermal_fuse power_supply (1) | - |
| K22038 | hotend_thermistor | umbilical_wiring dc_power_wiring controller_board (None) | umbilical_wiring dc_power_wiring controller_board (None) | - |
| K24856 | mains_power_input | umbilical_wiring host_computer controller_board (None) | umbilical_wiring host_computer controller_board (None) | - |
| K9040 | power_supply | power_supply mains_power_input dc_power_wiring (1) | power_supply mains_power_input dc_power_wiring (1) | - |
| K10788 | power_supply | firmware_config_macros bed_thermal_fuse bed_heater (None) | firmware_config_macros bed_thermal_fuse bed_heater (None) | - |

## Reading (pilot, n = 8; written after the run)
- No effect: the real log changed no first-place answer (0 fixed, 0 broken). Top 3 lost one case (K26231).
- Main reason: in 8 of 8 cases the log added no NEW positive symptom. When the log holds an error, the poster had already pasted that error into the first message (Klipper users are told to), so the graph had it from the text.
- 4 of 8 logs gave no error at all. 3 of these were long logs cut at about 65,000 characters by the fetch tool, so the error near the end was missing (K5329, K10788, K26095). The fixed "clean log" rule then adds weak negative evidence; in K26231 (flashing problem, Klipper never connected) this pushed the right part out of the top 3.
- One reader false positive: "MCU 'can0' shutdown" (an ADC shutdown) also matched the lost-communication pattern (K22038); no effect, since the text already gave it.
- Limits: n = 8 (pilot, stopped early, see protocol addendum 2); mixed printers, not Voron 0.2; logs cut; zipped logs skipped.
- Consistent with the simulated-log result (54 -> 57, no top-3 change): a log helps only when it holds evidence the user did not already report. For forum users who paste the error, that is rare.
