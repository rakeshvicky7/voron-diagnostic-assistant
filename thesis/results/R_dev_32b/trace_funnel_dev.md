# Where arm R goes wrong (dev, model qwen2.5:32b-instruct)

43 cases traced from the saved answers (0 without saved answers). No model calls; the trace is the model's stated reasoning (written steps), which need not be its exact internal computation.

## Funnel

| Stage | Cases |
|---|---|
| A correct part among the candidates (step 1) | 37/43 (86 %) |
| B correct part first after the check (step 2) | 26/43 (60 %) |
| C correct part first after the self-critique (final) | 21/43 (49 %) |
| Correct part in the final top 3 | 38/43 (88 %) |

## Error types (cases not right first)

| Type | Cases |
|---|---|
| 1 never considered (graph also misses) | 3 |
| 1 never considered (graph has it) | 2 |
| 2 ranked too low by check | 7 |
| 3 moved down by self-critique | 10 |

## What the self-critique did

| Effect | Cases |
|---|---|
| fixed | 5 |
| broke | 10 |
| moved | 4 |
| unchanged | 24 |

## Other signals

- Model listed a correct part as 'already replaced' (and so pushed it down): 1 cases.
- Observations extracted per message: mean 2.1.

### Examples: 1 never considered (graph also misses)

- **P08** answer filament_material; model's first: belt(s) loose or worn (ranks: candidates None, check None, final None, graph 4). Observations: Print splits at a certain height | Some layers come out thin and weak | The issue persists after the initial problem
- **P13** answer bed_plate_carrier; model's first: lead screw / anti-backlash nut binding or worn (ranks: candidates None, check None, final None, graph 4). Observations: Regular wobble in layer height | Repeating wave on the walls
- **R12** answer slicer_settings; model's first: gap between PTFE/heatbreak and nozzle (leak or jam) (ranks: candidates None, check None, final None, graph 5). Observations: Horizontal bands on only one face of a test cube | Bands follow the printer's orientation

### Examples: 1 never considered (graph has it)

- **R07** answer extruder_motor; model's first: loose toolhead parts / carriage screws (ranks: candidates None, check None, final None, graph 3). Observations: Loud knocking noise each time the toolhead changes direction | Prints look fine
- **R09** answer xy_motors_drivers; model's first: wrong Z position_endstop / saved Z offset (ranks: candidates None, check None, final None, graph 3). Observations: Printer treats current toolhead position as home position after restart

### Examples: 2 ranked too low by check

- **P05** answer host_computer; model's first: board resets / USB link drops (overheated driver, USB cable, EMI) (ranks: candidates 2, check 2, final 2, graph 1). Observations: The printer randomly freezes in the middle of a print. | Klipper and the Raspberry Pi stop responding. | The print halts.
- **R08** answer part_cooling_fan; model's first: bad connector in the toolhead/umbilical board link (ranks: candidates 1, check 2, final 3, graph 1). Observations: Both part cooling fans turn a few times, stop, and repeat. | Hotend fan is functioning properly.
- **R10** answer x_linear_rail; model's first: belt(s) loose or worn (ranks: candidates 4, check 2, final 3, graph 1). Observations: First layer has a band of bad squish along X near the front | Alternate lines differ in height

### Examples: 3 moved down by self-critique

- **P01** answer hotend_fan; model's first: wet filament (ranks: candidates 1, check 1, final 3, graph 1). Observations: Filament suddenly stops feeding during prints. | Issue occurs inconsistently, sometimes after 5 minutes and other times after 5 hours. | The filament end comes out swollen, indicating it melted inside the hotend. | Hoten
- **R05** answer bed_plate_carrier; model's first: Z endstop switch or mount loose / sagging (ranks: candidates 1, check 1, final 2, graph 1). Observations: First layer is good at the front but too high at the back. | Issue persists despite performing a bed mesh.
- **R11** answer umbilical_wiring; model's first: hotend PID not tuned (temperature oscillates / heater error) (ranks: candidates 1, check 1, final 2, graph 1). Observations: Hotend temperature graph shows sudden spikes and dips | Prints sometimes stop with temperature errors
