# Where arm R goes wrong (dev, model qwen2.5:32b-instruct)

43 cases traced from the saved answers (0 without saved answers). No model calls; the trace is the model's stated reasoning (written steps), which need not be its exact internal computation.

## Funnel

| Stage | Cases |
|---|---|
| A correct part among the candidates (step 1) | 36/43 (84 %) |
| B correct part first after the check (step 2) | 23/43 (53 %) |
| C correct part first after the self-critique (final) | 24/43 (56 %) |
| Correct part in the final top 3 | 37/43 (86 %) |

## Error types (cases not right first)

| Type | Cases |
|---|---|
| 1 never considered (graph also misses) | 4 |
| 1 never considered (graph has it) | 3 |
| 2 ranked too low by check | 8 |
| 3 moved down by self-critique | 4 |

## What the self-critique did

| Effect | Cases |
|---|---|
| fixed | 5 |
| broke | 4 |
| moved | 2 |
| unchanged | 32 |

## Other signals

- Model listed a correct part as 'already replaced' (and so pushed it down): 1 cases.
- Observations extracted per message: mean 2.2.

### Examples: 1 never considered (graph also misses)

- **P08** answer filament_material; model's first: belt(s) loose or worn (ranks: candidates None, check None, final None, graph 4). Observations: Print splits at a certain height | Some layers come out thin and weak | The issue persists after a certain height
- **P13** answer bed_plate_carrier; model's first: lead screw / anti-backlash nut binding or worn (ranks: candidates None, check None, final None, graph 4). Observations: Regular wobble in layer height | Repeating wave on the walls
- **R12** answer slicer_settings; model's first: X rail dry, dirty or damaged (ranks: candidates None, check None, final None, graph 5). Observations: Horizontal bands on only one face of a test cube | Bands follow printer orientation

### Examples: 1 never considered (graph has it)

- **R07** answer extruder_motor; model's first: loose toolhead parts / carriage screws (ranks: candidates None, check None, final None, graph 3). Observations: Loud knocking noise each time the toolhead changes direction | Prints look fine
- **R09** answer xy_motors_drivers; model's first: board resets / USB link drops (overheated driver, USB cable, EMI) (ranks: candidates None, check None, final None, graph 3). Observations: Printer treats current toolhead position as home position after restart | Issue started after a restart
- **R10** answer x_linear_rail; model's first: Z endstop switch or mount loose / sagging (ranks: candidates None, check None, final None, graph 1). Observations: First layer has a band of bad squish along X near the front | Alternate lines differ in height

### Examples: 2 ranked too low by check

- **P06** answer umbilical_wiring; model's first: heater cartridge loose in the block / missing sock (heat loss) (ranks: candidates 2, check 4, final 2, graph 1). Observations: Klipper keeps shutting down with heater errors during prints | Sometimes the hotend temperature drops suddenly
- **P14** answer z_motor_leadscrew; model's first: Z rails binding / misaligned with the lead screw (ranks: candidates 2, check 2, final 2, graph 1). Observations: Loud groaning noise when the bed moves down | Noise occurs at the back of the printer
- **R04** answer power_supply; model's first: board resets / USB link drops (overheated driver, USB cable, EMI) (ranks: candidates 3, check 2, final 2, graph 2). Observations: Long prints fail halfway with 'lost communication with mcu' | Short prints are fine | Only power cycling recovers

### Examples: 3 moved down by self-critique

- **R05** answer bed_plate_carrier; model's first: Z endstop switch or mount loose / sagging (ranks: candidates 1, check 1, final 2, graph 1). Observations: First layer good at the front but clearly too high at the back | Issue persists even after bed mesh calibration
- **C01** answer extruder_motor; model's first: speed / flow too high for the hotend (ranks: candidates 1, check 1, final 2, graph 2). Observations: Every print looks thin and weak | Walls have gaps | Top layers not closed
- **C03** answer hotend_heater; model's first: PSU weak / overload protection trips (ranks: candidates 1, check 1, final 2, graph 1). Observations: Hotend heats very slowly | Printer stops with 'heater not heating at expected rate'
