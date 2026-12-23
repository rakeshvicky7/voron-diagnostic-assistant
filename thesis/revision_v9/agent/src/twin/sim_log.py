"""Simulated machine logs (industry-style environment for the test cases).

For a test case we know the faulty part. The virtual printer (virtual_printer.py) is run with that fault, and a LOG WRITER
writes only what Klipper itself records in klippy.log: temperatures over time, error messages and shutdowns, lost MCU
communication, restarts of the host. It writes nothing Klipper cannot sense (belt tension, pulley grip, rail friction,
fan speed, print quality), because the Voron's motors and fans have no feedback.
A separate LOG READER turns the log text back into symptoms of the symptom graph, with fixed rules that never see the
answer: Klipper error patterns, plus three checks of the temperature curve chosen before any test (thresholds below).
A clean log is also evidence: no heater, ADC or communication error was recorded.

Caveat to report: the virtual printer and the symptom graph were built from the same knowledge, so logs written from the
virtual printer 'speak the graph's language'. Gains measured with them are an optimistic estimate.
"""
import hashlib, statistics
try:
    from .virtual_printer import VirtualPrinter
except ImportError:
    from virtual_printer import VirtualPrinter

AMBIENT = 22.0
OFF_ROOM_C, OSC_STD_C, SPIKE_C = 8.0, 2.5, 15.0      # fixed in advance: reading off at rest, swing at target, single-step jump


def write_log(part, case_id, severity=0.6):
    """klippy.log-style text for a printer with this faulty part (deterministic per case)."""
    seed = int(hashlib.md5(case_id.encode()).hexdigest(), 16) % 1000
    vp = VirtualPrinter(part, severity, seed); lg = vp.hp_log; z = vp.z
    L = ["Starting Klippy...", "Loaded MCU 'mcu' (SKR Pico)", "Configured MCU 'mcu'"]
    if any(e.startswith("mcu 'mcu': Unable") for e in lg["errors"]):
        L.append("mcu 'mcu': Unable to connect"); L.append("Klippy shutdown"); return "\n".join(L)
    if "web interface does not load" in lg["errors"]: L.append("[host] moonraker: no response from Klippy host")
    hot, bed = lg.get("hot", []), lg.get("bed", [])
    step = max(1, len(hot) // 60)
    for i in range(0, len(hot), step):
        h = hot[i]; b = bed[i] if i < len(bed) else -1
        L.append(f"Stats {i}: extruder: temp={h if h >= 0 else 'ERR'} heater_bed: temp={b if b >= 0 else 'ERR'}")
    for ev in lg.get("events", []):
        L.append("--- log ends without shutdown message (power lost) ---")
        if lg.get("restarted"): L.append("Starting Klippy... (printer came back on)")
    for e in lg.get("errors", []):
        if e != "web interface does not load": L.append(f"!! {e}"); L.append("Transition to shutdown state")
    if lg.get("pi_reboot") and not lg.get("events"): L.append("[host] system reboot detected (uptime reset)")
    if z.get("error"): L.append(f"!! {z['error']}")
    try:
        if vp.visual().get("runout_pause"): L.append("Filament runout detected: PAUSE")   # Klipper logs the runout event and the pause
    except Exception: pass
    return "\n".join(L)


def read_log(text):
    """Log text -> {symptom: confidence}. Rules only (no answer, no model)."""
    import re
    from fmea.engine import KLIPPER, link
    ev = {}
    errs = [l[3:] for l in text.splitlines() if l.startswith("!! ")]
    for e in errs + [l for l in text.splitlines() if "Unable to connect" in l]:
        hit = False
        for rx, sids in KLIPPER:                     # Klipper's exact messages first (no free-text reading of log lines)
            if re.search(rx, e.lower()):
                for s in sids: ev[s] = 0.95
                hit = True
        if not hit:                                  # other messages (e.g. homing errors): phrase matching
            for s, c in link(e).items():
                if c > 0: ev[s] = 0.95
    if "no response from Klippy host" in text: ev["web_dead"] = 0.9
    if "runout detected" in text.lower(): ev["runout_msg"] = 0.95
    if "(power lost)" in text: ev["all_power_off"] = 0.9; ev["comes_back_on"] = 0.9 if "came back on" in text else -0.7
    if "system reboot detected" in text: ev["pi_reboots"] = 0.9
    hot = [float(l.split("extruder: temp=")[1].split()[0]) for l in text.splitlines() if "extruder: temp=" in l and "temp=ERR" not in l.split("heater_bed")[0]]
    if hot:
        if abs(hot[0] - AMBIENT) > OFF_ROOM_C: ev["temp_off_room"] = 0.85
        if any(abs(b - a) > SPIKE_C and abs(c - a) < SPIKE_C / 3 for a, b, c in zip(hot, hot[1:], hot[2:])): ev.setdefault("hot_spikes", 0.8)  # jumps and comes back
        tail = hot[int(len(hot) * 0.6):]
        if len(tail) >= 5 and max(tail) > 150 and statistics.pstdev(tail) > OSC_STD_C: ev.setdefault("pid_osc", 0.8)
    if not errs and "(power lost)" not in text:             # a clean log: these errors did not happen
        for s in ("adc_error", "hot_not_heat", "bed_not_heat", "lost_comm", "timer_close"): ev.setdefault(s, -0.6)
    return ev
