"""Build the post-freeze test set (cases_v2) from the new forum threads.
Texts = paraphrase of the topic starter's OPENING post only (symptoms, messages, what was tried; no cause, no fix).
Run: python build_v2.py   -> writes cases_v2.json, cases_v2.csv, and prusa_v2/cases.json (9 old dev + new held)."""
import json, csv, os, shutil

URL = {}
for line in open("new_urls.txt"):
    k, u = line.split(maxsplit=1); URL[k] = u.strip()

# (note id, model, date, primary, ok, label_basis, how confirmed, text)
R = [
("N01", "MK4", "not shown", "hotend_thermistor", ["hotend_thermistor"], "M",
 "Closing post says the hotend thermistor was replaced; poster name not visible on the page",
 "I have two MK4s, both with a silicone sock, and both passed every self-test on firmware 5.0.1. I re-ran the tests to try to fix a first layer that comes out too high. On 5.1.0 one of the printers keeps failing the hotend heater test with the sock on; with the sock taken off it passes. The sock option is enabled in the menu and the other MK4 passes with its sock. Is this another firmware bug?"),
("N02", "Core One+ (upgraded from MK4S)", "2026-03-04", "xy_pulleys_idlers", ["xy_pulleys_idlers"], "H",
 "Topic starter: X pulley grub screw slightly loose, tightened",
 "Just converted my MK4S to a Core One+. After calibration and belt tuning (upper belt 98 Hz, lower 92 Hz) my test prints show severe layer shifts. I checked every step during the upgrade. No error messages. Any troubleshooting ideas?"),
("N03", "MK4 (factory assembled)", "2024-07-03", "xy_pulleys_idlers", ["xy_pulleys_idlers"], "H",
 "Topic starter: set screw on the X-axis pulley had loosened, tightened, perfect Benchy",
 "Brand-new assembled MK4. My first Benchy with the included PLA has a layer shift of about 1-1.5 mm where infill changes to surface, and it repeats on later prints. I used the belt tuner app and loosened the Y belt into the recommended range, switched to Prusament PLA, and printed with and without another printer running nearby. Pushing the hotend, extruder and bed by hand, everything feels solid."),
("N04", "Core One (factory assembled)", "2025-10-21", "extruder_idler", ["extruder_idler"], "MH",
 "Topic starter: replaced extruder main plate and idler assembly (printed bogie-idler version); under-extrusion and skipping gone",
 "New pre-assembled Core One. On unboxing there was filament stuck in the extruder, and loading new PLA skipped. Cleaning debris near the extruder gear helped loading, but prints still fail with severe under-extrusion after 5-10 minutes; with PETG the heatbreak reaches about 40-42 C. I tried lid and door open/closed, temperature changes, a custom heatbreak target in G-code, higher chamber fan speed, gearbox recalibration, gear cover bolt adjustment, idler tension changes, cleaning the filament sensor, adjusting the Bowden tube, slower speeds and less spool friction."),
("N05", "Core One", "2025-12-01", "hotend_thermistor", ["hotend_thermistor"], "M",
 "Topic starter: replacement part on its way, old one easy to remove; thread marked solved (working state not reported)",
 "Just received my first printer and get MINTEMP errors for the hotend. I measured the printhead thermistor with a multimeter: the reading jumps around and goes into megaohms. Can I swap only that part or do I need a complete hotend?"),
("N06", "MK4S (upgraded from MK4)", "not shown", "firmware_configuration", ["firmware_configuration"], "H",
 "Topic starter: printer type had not been changed in the printer menu",
 "I installed the MK4 to MK4S upgrade kit and flashed firmware 6.1.3. When I slice with the MK4S profile in PrusaSlicer, the printer says the printer model doesn't match. Is this intended?"),
("N07", "MK4S (upgraded from MK3S+)", "2025-01-04", "firmware_configuration", ["firmware_configuration"], "H",
 "Topic starter: changed printer type on the display from MK4 to MK4S; warning gone",
 "Finished my MK3S+ to MK4S upgrade; it all works physically. Latest PrusaSlicer and firmware installed, files sliced with the MK4S and PETG profiles, but every file triggers a warning that it was sliced for a different printer / the G-code is not fully compatible. If I continue it prints normally. I disabled binary G-code but the warning stays."),
("N08", "Core One", "2026-04-15", "loadcell", ["loadcell", "heatbreak_heatsink"], "MH",
 "Topic starter: new loadcell/heatsink assembly fixed it",
 "Had my Core One since June with only small issues. After the latest firmware upgrade I re-ran all calibrations and it now fails at the loadcell step after tapping the nozzle, every time. Firmware flashed correctly from USB. Is there a hidden step beyond flashing and calibrating?"),
("N09", "Core One (kit)", "2025-08-02", "loadcell", ["loadcell"], "M",
 "Topic starter relays support: loadcell is bad; replacement pending (not yet swapped)",
 "Just finished building the Core One kit. The loadcell test only passes if I push up on the nozzle quite hard, and the live values swing around zero. The Z-axis test always fails at the first tap of the nozzle on the bed; afterwards the loadcell reads about -10.6. I tried raising the bed and loosening and lowering the nozzle. Does this mean a faulty loadcell?"),
("N10", "MK4S", "2026-01-12", "display_knob", ["display_knob"], "H",
 "Topic starter: new xLCD works (not the ribbon cable)",
 "My MK4S worked fine until today: on boot the display stays completely dark. Fans run about 5 seconds, then stop, and it beeps. The only recent change was a firmware upgrade to 6.4. Support had me reseat the display ribbon cable and downgrade to 6.2.6; neither helped, and now the printer also does not show up on the network."),
("N12", "MK4", "2024-07-03", "display_knob", ["display_knob", "wiring_connectors"], "MH",
 "Topic starter: support sent a new display and cable; working since the screen swap",
 "One-year-old MK4 that I had not used for about six months. After reconnecting and starting a print, the display works at boot and updates to firmware 6.0.3, but then shows a black screen with occasional flicker and short full-white flashes. No error message."),
("N13", "Core One", "2025-06-08", "extruder_idler", ["extruder_idler", "extruder_gearbox"], "H",
 "Topic starter: removed the idler and found a piece of PLA rolling inside it; removed, fixed",
 "Prints come out fine, but one 3-hour print stopped extruding around 84% while the head kept moving (room 29 C, closed door, so I suspect heat creep). There was filament stuck on top of the extruder; I opened the idler twice to clear it. Since then there is a constant clicking/knocking from the extruder. Will it get worse, and should I open the idler to clean?"),
("N14", "Core One", "2025-03-16", "xy_motors", ["xy_motors"], "MH",
 "Topic starter: X-axis motor replaced (support sent it)",
 "Some prints were off, so I checked the belts: about 70 Hz, too low. I tightened and retuned them to 85 Hz. Since then there is a new noise, like a loose screw or a bearing, and I can't locate it. Has anyone seen this?"),
("N15", "Core One+ (kit)", "2026-01-22", "xy_pulleys_idlers", ["xy_pulleys_idlers"], "H",
 "Topic starter: replaced the idler pulley bearings and used 3 mm dowel pins; rattle completely gone",
 "Built a new Core One+ kit and printed happily for a few weeks. In the last week a clicking/rattle developed from the Y-axis stepper area, in time with the lower belt only. It is not the linear bearing. Loosening and re-tensioning the belts made no difference. Print quality is fine, but the noise is growing."),
("N16", "MK4S (kit)", "2024-10-17", "print_fan", ["print_fan"], "H",
 "Topic starter: new print fan, printer works",
 "Built my MK4S kit; the very first calibration, the fan test, fails: the print fan only reaches about 4800 rpm, below the required speed. After updating to 6.1.3 I checked the cable loom and the LoveBoard, ran the calibration 50+ times with the fan mounted and removed, and did 10+ factory resets. PLA prints work, but ASA prints fail because of the fan."),
("N17", "MK4", "2024-09-02", "firmware_configuration", ["firmware_configuration"], "H",
 "Topic starter: SSID in prusa_printer_settings.ini had the wrong letter case; corrected",
 "After updating my MK4 to firmware 6.1.2 the WiFi stopped working; wired Ethernet works. SSID and password are still set. The release notes say the new bootloader reflashes the ESP module on each boot. I reverted to 5.1.0 and ran the WiFi module setup, which reported a successful flash, but WiFi still fails, and the bootloader will not downgrade."),
("N18", "Core One+ (factory assembled)", "2026-01-10", "extruder_gearbox", ["extruder_gearbox", "extruder_idler"], "H",
 "Topic starter: filament jammed in the drive gears at the top of the extruder (nozzle fine); cut and pulled out, reloaded",
 "One-month-old assembled printer. The extruder started clicking loudly mid-print so I stopped it. The PETG is now completely stuck and cannot be pushed in or pulled out, even with the nozzle at 290 C. With the idler latch open I can barely see a strip of filament. I started removing the nozzle with the supplied wrenches but it jammed partway. The cold-pull and stuck-filament articles did not help."),
("N19", "Core One", "2025-12-21", "wiring_connectors", ["wiring_connectors"], "MH",
 "Topic starter: heatbed connectors had been installed upside down; one loosened and lost contact",
 "My heatbed stopped heating after two ASA prints (about 14 hours total) on a third-party textured sheet. The bed looks undamaged. I measured no resistance across the contacts; the thermistor reading does change with a hairdryer. Support chat agreed a new bed was needed and I ordered one, plus a Prusa sheet."),
("N20", "MK4", "not shown", "wiring_connectors", ["wiring_connectors"], "MH",
 "Poster's own update (name not visible): continuity break at a crimp in the power-panic lead; re-terminated, works",
 "Installing my known-good MK4 in an enclosure with the Prusa PSU quick-release cable. On startup I get the red power panic screen. With my old power panic cable there is no error. I checked the harness visually and found nothing; I have not tested continuity yet."),
("N21", "Core One (kit)", "~2025-10-30", "ptfe_filament_path", ["ptfe_filament_path", "filament_sensor"], "MH",
 "Topic starter: short PTFE tube pushed too far into the side handle, fouling the sensor lever",
 "New Core One kit owner. My first filament run-out was messy: the side sensor near the spool did not alert me before the filament ran out, and I had to work the filament out. Do I need to unscrew the fitting to remove it? Should the side sensor have caught the end first? All sensor calibrations passed."),
("N22", "Core One (kit)", "2025-10-13", "ptfe_filament_path", ["ptfe_filament_path", "filament_sensor"], "M",
 "Topic starter: shortened the Bowden into the side sensor by ~1/4 inch; print then paused at the filament end (tested by hand)",
 "My kit-built Core One has worked well for months. Twice a spool ran out overnight and the printer did not pause for a spool change; it carried on printing with nothing coming out. Should the side filament sensor detect the end and pause?"),
("N23", "MK4S (upgraded from MK4)", "before 2024-12-01", "nozzle", ["nozzle"], "MH",
 "Topic starter: the nozzle thumbscrews were slightly loose",
 "Self-built MK4 that printed mostly PETG with very few failures. Since the MK4S upgrade, prints show layer shifts and blobs. After cancelling a print, filament keeps coming out as if the gears keep pushing. Z moves sometimes take about 30 seconds to start. I recalibrated several times and reinstalled PrusaSlicer."),
("N24", "MK4S (kit)", "2024-12-31", "nozzle", ["nozzle"], "H",
 "Topic starter: nozzle was seated low; pushed up and thumbscrews retightened, working",
 "Every print's first layer comes out far too low. I have calibrated the X, Y and Z axes many times with the same result. What could fix it?"),
("N25", "MK4S (upgraded from MK4)", "2025-07-19", "print_fan", ["print_fan"], "H",
 "Topic starter: print fan mount brackets not fully inserted",
 "Upgrading my MK4 to MK4S with the kit. Everything goes together, but when the nozzle is set to the height the instructions show, the nozzle tip sits above the part-cooling fan shroud."),
("N26", "MK4S (upgraded from MK4)", "2025-02-28", "xy_belts", ["xy_belts"], "H",
 "Topic starter: Y-axis belt holder installed the wrong way round",
 "After upgrading my MK4 to MK4S everything works, but the Y-axis calibration fails. It never failed on the MK4. I installed the two new parts on the Y axis and think they are correct. Can a belt that is too tight cause this, or is it a firmware bug?"),
("N27", "Core One (kit)", "2025-08-06", "enclosure_chamber", ["enclosure_chamber"], "H",
 "Topic starter: new chamber fan; old one's speed sensor was defective",
 "After building the Core One kit I ran the calibrations and fan tests. Then a message says the chamber fan is not spinning, but the fans do spin, react to speed changes and regulate the chamber temperature while printing. They are connected correctly and the green LEDs on the xBuddy extension are on."),
("N28", "MK4S (factory assembled)", "2024-12-30", "extruder_gearbox", ["extruder_gearbox"], "H",
 "Topic starter: ran the extruder gear calibration that had been skipped at setup; clicking gone",
 "Factory-assembled MK4S, about 5 weeks old. After a week of printing an intermittent clicking started from the extruder while it feeds; quality looks fine but I see odd layer lines on silk PLA. I raised and lowered nozzle temperature, adjusted idler tension both ways, did cold pulls, swapped 0.4 for 0.6 nozzle, and it still clicks even with the tensioner fully open."),
("N29", "MK4S (kit)", "2025-02-15", "extruder_gearbox", ["extruder_gearbox"], "MH",
 "Topic starter: rebuilt the Nextruder planetary gear assembly with more grease so it turns freely; 'seems fixed'",
 "Just finished the MK4S kit and the gearbox alignment gives trouble. During alignment there is a constant ticking and I can see the gear through the idler. When snugging the screws it grinds and the motor stalls. Re-aligned with barely snug screws; now filament stalls, the extruder squeals, and the motor stalled during an unload. Idler tension is per the instructions and I greased the gearbox."),
("N30", "Core One (factory assembled)", "2025-06-22", "z_motors_leadscrews", ["z_motors_leadscrews", "z_frame_rods"], "MH",
 "Topic starter: loosen/cycle/retighten procedure for trapezoidal-nut mounts and bearing parts 'helped a lot'",
 "New factory-assembled Core One. The Z leadscrews are very noisy and vibrate heavily during calibration and fast bed moves. Is this normal?"),
("N31", "Core One (factory assembled)", "2025-11-10", "loveboard_toolhead_cable", ["loveboard_toolhead_cable"], "H",
 "Topic starter: new hotend fan changed nothing; new LoveBoard from Prusa cleared the error",
 "About 500 hours on my Core One. During an overnight PLA print it stopped with 'Hotend fan not running'. The fan seems to spin, but the fan test keeps failing. I removed and cleaned the fan with compressed air, reinstalled it, checked all wiring and the plug."),
("N32", "MK4S (upgraded from MK4)", "2024-11-10", "hotend_heater", ["hotend_heater"], "H",
 "Topic starter: heater measured 16.8 ohm (too high); support sent a new heater, solved",
 "After converting to MK4S the nozzle heater self-test fails: it reaches about 190 C without the sock and 162 C with it, below what the test requires. If I skip it, a thermal runaway error (#26204) comes after about 1.5 hours. With the high-flow nozzle the heater PWM hits 100% on long moves and the temperature drops from 235 to about 229 C; with the normal nozzle it ran at 70-80%. About 408 print hours."),
("N33", "MK4S (upgraded from MK4)", "2024-10-08", "slicer_profile", ["slicer_profile", "print_fan"], "H",
 "Topic starter: limited the PETG part-cooling fan to 25% (profile had 40%); runaway gone",
 "Just upgraded MK4 to MK4S. On my first prints the hotend reaches target, but once printing the actual temperature falls below the set value, and after 8-9 layers the print stops with a thermal runaway error, at the same point on two prints. I updated PrusaSlicer to 2.8.1, used the MK4S HF0.4 profile and resliced. No sock fitted."),
]

parts = {p["id"] for p in json.load(open("components.json"))["components"]}
cases, rows = {}, []
for i, (nid, model, date, prim, ok, lb, how, text) in enumerate(R, 1):
    assert prim in parts and all(o in parts for o in ok) and prim in ok, nid
    cid = f"PN{i:03d}"
    cases[cid] = {"split": "held", "text": text, "primary": prim, "ok": ok, "source": URL[nid],
                  "model": model, "date": date, "label_basis": lb, "confirmed": how, "note_id": nid, "llm_top3": []}
    rows.append([cid, nid, model, date, prim, ";".join(ok), lb, how, URL[nid], text])

json.dump(cases, open("cases_v2.json", "w"), indent=1, ensure_ascii=False)
with open("cases_v2.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["id", "note_id", "model", "date", "primary", "ok", "label_basis", "confirmed_by", "source", "text"]); w.writerows(rows)

# kit-ready folder: the 9 original dev cases (unchanged) + all new cases as held
old = json.load(open("/home/claude/work/prusa/cases.json"))
dev = {k: dict(v, llm_top3=[]) for k, v in old.items() if v["split"] == "dev"}
os.makedirs("prusa_v2", exist_ok=True)
json.dump({**dev, **cases}, open("prusa_v2/cases.json", "w"), indent=1, ensure_ascii=False)
for f in ["pack.txt", "parts_info.json"]:
    shutil.copy(f"/home/claude/work/prusa/{f}", f"prusa_v2/{f}")
from collections import Counter
print(len(cases), "new held;", len(dev), "dev")
print(Counter(c["primary"] for c in cases.values()).most_common())
print(Counter(c["label_basis"] for c in cases.values()))
print(Counter(c["model"].split()[0] + (" " + c["model"].split()[1] if c["model"].startswith("Core") else "") for c in cases.values()))
