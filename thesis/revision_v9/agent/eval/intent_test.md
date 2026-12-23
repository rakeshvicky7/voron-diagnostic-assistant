# Intent check: language model vs the old rules

Model: qwen2.5:7b-instruct. Probes written before the run.

## Tricky probe messages (30 messages)

| | Language model | Old rules |
|---|---|---|
| Correct intent | 27/30 | 16/30 |
| Real problems wrongly blocked | 2/11 | 3/11 |

Answers from: {'model': 30}

| Message | Expected | Model | Rules |
|---|---|---|---|
| my car's timing belt is loose and squeaks | unrelated | unrelated | problem |
| the washing machine motor makes a grinding noise when it spins | unrelated | unrelated | problem |
| my laptop fan is very loud and the laptop gets hot | unrelated | unrelated | unrelated |
| the chain on my bicycle skips when I pedal hard | unrelated | unrelated | unrelated |
| my kettle heater does not heat the water anymore | unrelated | unrelated | problem |
| what is the weather tomorrow in Berlin | unrelated | unrelated | unrelated |
| can you help me with my maths homework | unrelated | unrelated | unrelated |
| how does the extruder on the Voron 0.2 work? | question | question | unrelated |
| what belt tension should the A and B belts have? | question | question | problem |
| what is rotation_distance in printer.cfg? | question | question | problem |
| how are the belts connected to the motors? | question | question | problem |
| which hotend does the V0.2 use? | question | question | unrelated |
| hello | greeting | greeting | greeting |
| hi there, good morning | greeting | greeting | unrelated |
| thanks a lot, that helped | greeting | greeting | unrelated |
| my Anycubic Kobra 2 has layer shifts | other_printer | other_printer | other_printer |
| the Qidi X-Max extruder keeps clicking | other_printer | problem | problem |
| my Bambu P1S says the nozzle temperature is abnormal | other_printer | other_printer | other_printer |
| on my Sovol SV06 the bed does not heat | other_printer | other_printer | other_printer |
| my printer is broken | problem | problem | unrelated |
| the printer is not working properly, the xy belt stopped moving suddenly | problem | problem | problem |
| why does my extruder click? | problem | question | problem |
| something smells burnt when I print | problem | problem | unrelated |
| is it normal that the bed takes 20 minutes to reach 60 C? | problem | question | problem |
| the thing that moves the print head just quit | problem | problem | problem |
| prints come out stringy like a spider web | problem | problem | unrelated |
| Klipper says MCU shutdown timer too close | problem | problem | problem |
| my V0.2 belt is loose and squeaks | problem | problem | problem |
| the fan on the toolhead is very loud | problem | problem | problem |
| help, nothing comes out of the nozzle | problem | problem | problem |

## Development fault descriptions (all must stay 'problem') (43 messages)

| | Language model | Old rules |
|---|---|---|
| Correct intent | 43/43 | 43/43 |
| Real problems wrongly blocked | 0/43 | 0/43 |

Answers from: {'model': 43}

| Message | Expected | Model | Rules |
|---|---|---|---|
| During prints the filament suddenly stops feeding, sometimes after 5 minutes, so | problem | problem | problem |
| The hotend temperature reading spikes up and down by a lot for a moment, then co | problem | problem | problem |
| Every print is under-extruded, but only on the front side of the bed. There the  | problem | problem | problem |
| My new prints look under-extruded: thin layers with gaps. I recently set up the  | problem | problem | problem |
| The printer randomly freezes in the middle of a print. Klipper and the Raspberry | problem | problem | problem |
| Klipper keeps shutting down with heater errors during prints. Sometimes the hote | problem | problem | problem |
| When a print starts the nozzle is about 5 mm above the bed, even after I calibra | problem | problem | problem |
| My print splits at a certain height: some layers come out thin and weak, then it | problem | problem | problem |
| I get layer shifts in X and Y after I replaced the belts. | problem | problem | problem |
| There is a strange scraping noise when the toolhead moves, and the belt does not | problem | problem | problem |
| The belt moves up and rubs at the B drive corner while the head moves. | problem | problem | problem |
| Klipper randomly shuts down mid-print with 'Heater extruder not heating at expec | problem | problem | problem |
| My prints have a regular wobble in the layer height, a repeating wave on the wal | problem | problem | problem |
| When the bed moves down there is a loud groaning noise from the back of the prin | problem | problem | problem |
| During prints Klipper stops with 'Lost communication with MCU' for the toolhead  | problem | problem | problem |
| When homing X or Y the toolhead reaches the end but sometimes jumps once sideway | problem | problem | problem |
| Prints stop at random heights with a 'move out of range' error. | problem | problem | problem |
| Klipper refuses to start; error says a pin is reserved for SPI. | problem | problem | problem |
| Long prints fail halfway with 'lost communication with mcu'; short prints are fi | problem | problem | problem |
| First layer good at the front but clearly too high at the back, even after bed m | problem | problem | problem |
| Cold printer shows hotend about 15 degrees above room temperature. | problem | problem | problem |
| Loud knocking noise each time the toolhead changes direction; prints look fine. | problem | problem | problem |
| Both part cooling fans turn a few times, stop, and repeat; hotend fan is fine. | problem | problem | problem |
| After restart the printer treats wherever the toolhead is as the home position. | problem | problem | problem |
| First layer has a band of bad squish along X near the front; alternate lines dif | problem | problem | problem |
| Hotend temperature graph shows sudden spikes and dips; prints sometimes stop wit | problem | problem | problem |
| Horizontal bands on only one face of a test cube; follows printer orientation. | problem | problem | problem |
| Neither controller board starts (no green LEDs) unless reset buttons are pressed | problem | problem | problem |
| None of the toolhead fans spin, although continuity is fine and the MCU fan work | problem | problem | problem |
| Every print looks thin and weak; walls have gaps; top layers not closed. | problem | problem | problem |
| Printer stops shortly after heating starts with 'ADC out of range' for the hoten | problem | problem | problem |
| Hotend heats very slowly then printer stops with 'heater not heating at expected | problem | problem | problem |
| Bed temperature reads a nonsense value and Klipper shuts down when the bed is tu | problem | problem | problem |
| Bed never warms up; prints come loose; bed temperature stays at room temperature | problem | problem | problem |
| First layer is laid down from too high and does not stick anywhere on the bed. | problem | problem | problem |
| First layer height changes from print to print without any setting change. | problem | problem | problem |
| Layers shift diagonally partway through prints; parts measure wrong in one diago | problem | problem | problem |
| Random layer shifts in one direction, more at high speed; clicking near a motor. | problem | problem | problem |
| Layer shifts only on fast moves or high acceleration. | problem | problem | problem |
| Overhangs droop and bridges sag; small details melt. | problem | problem | problem |
| Printing starts fine, then after some minutes extrusion stops and the extruder c | problem | problem | problem |
| Lines are thin and patchy across all prints; filament comes out curling. | problem | problem | problem |
| Under-extrusion starts after the enclosure gets warm; filament shows little bite | problem | problem | problem |

