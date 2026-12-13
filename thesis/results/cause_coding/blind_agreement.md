# Blind second coding (RR) vs AI rater: 30 of 30 cases coded

Agreement 15/30 (50%); Cohen's kappa 0.11

| AI \ RR | E | M | K | L |
|---|---|---|---|---|
| E | 2 | 4 | 0 | 0 |
| M | 3 | 11 | 0 | 6 |
| K | 0 | 1 | 0 | 0 |
| L | 0 | 1 | 0 | 2 |

Missing information: AI 20/30, RR 17/30.

Disagreements:
- C05: AI E (prints come loose -> bed is really cold, so the heater, not the reading (thermistor), is at fault); RR M
- C12: AI E (extrusion stops after some minutes and clicks -> heat creep (hotend fan), not the motor); RR M
- C16: AI M (bed moving the wrong way fits Z direction in the configuration and motor wiring); RR L
- C19: AI M (config error on the extruder sensor: thermistor type or configuration; label close to an accepted alternative); RR L
- C21: AI M (ghosting fits toolhead stiffness and input-shaper configuration (accepted)); RR L
- H29: AI M (cold reading 15 C high fits configuration (sensor type) and thermistor (accepted)); RR L
- H37: AI E (hand-extruded line starts thick then thins -> filament diameter, not the hotend fan); RR M
- H47: AI L (label (pulleys) debatable: diagonal-only motion with working steppers fits kinematics configuration); RR M
- H49: AI M (wrong homing with correct STEPPER_BUZZ fits configuration and belt routing); RR E
- P10: AI M (scraping with belt not running straight fits pulley/idler and belt (accepted)); RR E
- P11: AI M (belt rubbing at a drive corner fits idler alignment and belt (accepted)); RR E
- P15: AI E (lost communication with the toolhead board -> toolhead cable, not the 24 V wiring); RR M
- R03: AI M (pin reserved for SPI: thermistor (PT100) configuration; label close to accepted configuration); RR L
- R20: AI M (cross-coupled axes fit motor wiring and configuration); RR L
- R30: AI K (accelerometer failure on one host model needs knowledge outside the pack); RR M

## Collapsed categories (computed after coding, for interpretation)
- E vs not E (reasoning error vs other): agreement 23/30, kappa 0.22; counts AI/RR {'E': (6, 5), 'other': (24, 25)}
- E / M+L / K (information-or-label merged): agreement 22/30, kappa 0.19; counts AI/RR {'E': (6, 5), 'K': (1, 0), 'ML': (23, 25)}
- 6 of 15 disagreements are AI M -> RR L (C16 C19 C21 H29 R03 R20): the model's choice is an accepted alternative (configuration vs part); the codebook does not separate M from L for these.
