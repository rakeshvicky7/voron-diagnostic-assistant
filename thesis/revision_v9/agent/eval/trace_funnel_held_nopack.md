# Where arm R goes wrong (held, no knowledge pack, model qwen2.5:32b-instruct)

101 cases traced from the saved answers (0 without saved answers). No model calls; the trace is the model's stated reasoning (written steps), which need not be its exact internal computation.

## Funnel

| Stage | Cases |
|---|---|
| A correct part among the candidates (step 1) | 84/101 (83 %) |
| B correct part first after the check (step 2) | 56/101 (55 %) |
| C correct part first after the self-critique (final) | 57/101 (56 %) |
| Correct part in the final top 3 | 85/101 (84 %) |

## Error types (cases not right first)

| Type | Cases |
|---|---|
| 1 never considered (graph also misses) | 7 |
| 1 never considered (graph has it) | 7 |
| 2 ranked too low by check | 19 |
| 3 moved down by self-critique | 11 |

## What the self-critique did

| Effect | Cases |
|---|---|
| fixed | 12 |
| broke | 11 |
| moved | 14 |
| unchanged | 64 |

## Other signals

- Model listed a correct part as 'already replaced' (and so pushed it down): 14 cases.
- Observations extracted per message: mean 3.4.

### Examples: 1 never considered (graph also misses)

- **R16** answer x_linear_rail; model's first: belt routed wrong / twisted / rubbing after re-belting (ranks: candidates None, check None, final 3, graph None). Observations: Strong ghosting on prints that input shaping cannot remove | Y resonance chart shows a large spike that looks like it belongs to X
- **H16** answer firmware_config_macros; model's first: A/B motor current too low / motor weak (skips at speed) (ranks: candidates None, check None, final 4, graph None). Observations: Printhead skips about 15 mm along X and Y during print | Skipping occurs at the same spot on the third layer | Grub screws checked and belts re-tensioned, no change
- **H22** answer firmware_config_macros; model's first: Z motor or coupler failed (ranks: candidates None, check None, final 3, graph None). Observations: Z axis lead screw is not moving during homing | X and Y axes work fine | Z motor only goes into hold at the end of homing | Z motor does not buzz in the stepper test | Endstops read correctly

### Examples: 1 never considered (graph has it)

- **C18** answer z_motor_leadscrew; model's first: print temperature / cooling / retraction wrong (ranks: candidates None, check None, final None, graph 1). Observations: Regular horizontal lines on all walls at the same height spacing.
- **C21** answer toolhead; model's first: slicer wall order / seams / flow settings cause surface artefacts (ranks: candidates None, check None, final None, graph 1). Observations: Ghost echoes next to sharp corners and letters
- **R15** answer filament_runout_sensor; model's first: board resets / USB link drops (overheated driver, USB cable, EMI) (ranks: candidates None, check None, final None, graph 1). Observations: Print pauses by itself during fast travel moves | Pauses happen at random points | Filament is still loaded

### Examples: 2 ranked too low by check

- **C16** answer z_motor_leadscrew; model's first: wrong Z position_endstop / saved Z offset (ranks: candidates 3, check 3, final 2, graph 2). Observations: Bed moves the wrong way during Z homing | Grinding noise at the end of Z homing
- **C26** answer umbilical_wiring; model's first: PSU weak / overload protection trips (ranks: candidates 2, check 2, final 2, graph 1). Observations: Hotend fan, part fan, and temperature control cut out at the same time | Intermittent occurrence
- **R17** answer hotend_heater; model's first: PSU weak / overload protection trips (ranks: candidates 2, check 2, final 2, graph 3). Observations: Power supply switches off when hotend starts heating | Printer restarts after power supply switches off

### Examples: 3 moved down by self-critique

- **C24** answer controller_board; model's first: Z endstop switch or mount loose / sagging (ranks: candidates 1, check 1, final 2, graph 2). Observations: Toolhead hits the X endstop and continues grinding
- **C27** answer filament_runout_sensor; model's first: Raspberry Pi software / SD card / OS problem (freezes, slow) (ranks: candidates 1, check 1, final 5, graph None). Observations: Prints pause by themselves | Filament is still loaded
- **C28** answer filament_material; model's first: print temperature / cooling / retraction wrong (ranks: candidates 1, check 1, final 3, graph 1). Observations: Popping sounds while printing | Rough surface finish | Lots of stringing | New spool of filament
