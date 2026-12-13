# Where arm R goes wrong (dev, no knowledge pack, model qwen2.5:32b-instruct)

43 cases traced from the saved answers (0 without saved answers). No model calls; the trace is the model's stated reasoning (written steps), which need not be its exact internal computation.

## Funnel

| Stage | Cases |
|---|---|
| A correct part among the candidates (step 1) | 36/43 (84 %) |
| B correct part first after the check (step 2) | 19/43 (44 %) |
| C correct part first after the self-critique (final) | 18/43 (42 %) |
| Correct part in the final top 3 | 33/43 (77 %) |

## Error types (cases not right first)

| Type | Cases |
|---|---|
| 1 never considered (graph also misses) | 1 |
| 1 never considered (graph has it) | 6 |
| 2 ranked too low by check | 17 |
| 3 moved down by self-critique | 1 |

## What the self-critique did

| Effect | Cases |
|---|---|
| fixed | 0 |
| broke | 1 |
| moved | 6 |
| unchanged | 36 |

## Other signals

- Model listed a correct part as 'already replaced' (and so pushed it down): 1 cases.
- Observations extracted per message: mean 2.1.

### Examples: 1 never considered (graph also misses)

- **P13** answer bed_plate_carrier; model's first: lead screw / anti-backlash nut binding or worn (ranks: candidates None, check None, final None, graph 4). Observations: prints have a regular wobble in the layer height | repeating wave on the walls

### Examples: 1 never considered (graph has it)

- **P03** answer umbilical_wiring; model's first: A/B motor current too low / motor weak (skips at speed) (ranks: candidates None, check None, final None, graph 2). Observations: Every print is under-extruded on the front side of the bed. | The extruder clicks and skips on the front side. | Printing at the back side is fine.
- **R07** answer extruder_motor; model's first: belt(s) loose or worn (ranks: candidates None, check None, final None, graph 3). Observations: Loud knocking noise each time the toolhead changes direction. | Prints look fine.
- **R09** answer xy_motors_drivers; model's first: position_max / homing or macro wrong ('Move out of range') (ranks: candidates None, check None, final None, graph 3). Observations: Printer treats current toolhead position as home after restart

### Examples: 2 ranked too low by check

- **P01** answer hotend_fan; model's first: hotend PID not tuned (temperature oscillates / heater error) (ranks: candidates 2, check 2, final 2, graph 1). Observations: Filament stops feeding suddenly during prints. | Issue occurs inconsistently (5 minutes to 5 hours). | Filament end comes out swollen, indicating melting and cooling inside the hotend. | Hotend temperature appears normal
- **P02** answer umbilical_wiring; model's first: hotend PID not tuned (temperature oscillates / heater error) (ranks: candidates 2, check 2, final 2, graph 1). Observations: Hotend temperature reading spikes up and down significantly. | The issue is intermittent.
- **P08** answer filament_material; model's first: wrong Z position_endstop / saved Z offset (ranks: candidates 3, check 4, final 4, graph 4). Observations: Print splits at a certain height | Some layers are thin and weak

### Examples: 3 moved down by self-critique

- **R06** answer hotend_thermistor; model's first: heater cartridge loose in the block / missing sock (heat loss) (ranks: candidates 1, check 1, final 2, graph 1). Observations: Cold printer shows hotend about 15 degrees above room temperature.
