"""Model-based diagnosis with the virtual printer (analysis-by-synthesis, no word matching).

The twin is used as a GENERATIVE model of the machine: for every hypothesis h = (part, failure mode) it is run at many
severities and random seeds with the technician's settings. From these runs the engine learns what each fault makes the
machine show: P(observation | h) for every observation slot (categorical: error message, flow state, shift axis, ...) and
every measurement (numbers: temperatures, resistances, voltages, extruded length, belt frequencies, ...).
Given what the technician observed and measured, it ranks the hypotheses by likelihood (Bayes, equal priors), explains
which observations each hypothesis reproduces or contradicts, and picks the next check with the largest expected
information gain (what to measure or look at next). Logs and images enter the same way: as observations (see sim_log.read_log).

    from twin.diagnose import Diagnoser
    d = Diagnoser(settings={"e_rotation_distance": 22.23})
    r = d.rank({"flow_state": "Starts fine, then stops mid-print", "fan_state": "No"}, {"hotend_actual_c": 245})
    d.next_check(obs, meas)
"""
import math, collections
try:
    from .virtual_printer import VirtualPrinter, PARTS, MODES
except ImportError:
    from virtual_printer import VirtualPrinter, PARTS, MODES

SEVERITIES = (0.15, 0.3, 0.45, 0.6, 0.75, 0.9)
SEEDS = (11, 12, 13, 14)
ALPHA = 0.5                          # Laplace smoothing for categorical observations
FLOOR = 0.02                         # a hypothesis never gets less than this per contradicting observation (model error)
# tolerance per measurement: absolute (units) or relative (fraction); a measured value 'matches' a run inside it
TOL = {"_c": (6.0, None), "_ohm": (None, 0.15), "_v": (0.25, None), "_mm": (None, 0.04), "_hz": (8.0, None), "_mms": (None, 0.05)}
GENERIC_NORMAL = {"psu_led": {"Yes, the LED is on"}, "cord_wiggle": {"No change"}, "crimp_tug": {"No change"}, "other_load": {"No"},
                  "wiggle": {"No change"}, "board_seen": {"Yes, it is listed"}, "fuse_state": {"About 0 ohm (closed)"}, "error_message": {"none"},
                  "recent_change": {"nothing"}, "which_temp": {"Neither, both look normal"}, "cold_reading": {"Matches room temperature"},
                  "part_fan_state": {"Yes, it spins"}, "fan_state": {"Yes, always"}, "temp_behaviour": {"Steady at target"},
                  "z_by_hand": {"Smooth"}, "hand_push": {"Easy"}, "z_no_screw": {"Slides freely"}, "endstop_push": {"No, it is firm"},
                  "bed_push": {"No, it is firm"}, "pulley_marks": {"No, they still line up"}, "slow_test": {"Works at 2 mm/s"}}
FIXED = {"room_c", "print_temp_c", "print_speed_mms", "layer_height_mm", "line_width_mm", "axis_name", "axis_cmd_mm", "extrude_cmd_mm",
         "hotend_target_c", "bed_target_c"}          # settings echoed back, not evidence


def tol(key, val):
    for suf, (a, r) in TOL.items():
        if key.endswith(suf): return a if a is not None else abs(val) * r + 1e-6
    return abs(val) * 0.05 + 1e-6


def hypotheses():
    """(part, mode) for every failure mode of the twin, plus the healthy printer."""
    H = [(None, None)]
    for p in PARTS:
        ms = MODES.get(p)
        if not ms: H.append((p, None)); continue
        lo = 0.0
        for lim, m in ms:
            H.append((p, m)); lo = lim
    return H


class Diagnoser:
    def __init__(self, settings=None):
        self.settings = settings or {}
        self.runs = collections.defaultdict(list)          # (part, mode) -> [(severity, obs, meas)]
        self.normal = collections.defaultdict(set)         # slot -> answers of the HEALTHY printer (used when a fault run does not show a slot)
        for p in [None] + PARTS:
            for s in SEVERITIES:
                for seed in SEEDS:
                    vp = VirtualPrinter(p, s, seed, settings=self.settings); o, m = vp.observations()
                    self.runs[(p, vp.mode if p else None)].append((s, o, m))
                    if p is None:
                        for k, v in o.items(): self.normal[k].add(v)
        for k, v in GENERIC_NORMAL.items(): self.normal[k].update(v)

    def _same(self, k, run_value, v):
        """Does an observed answer agree with a simulated run? A slot the run does not show ('n/a') agrees with a NORMAL answer:
        the simulated fault does not touch it, so the technician would see the healthy behaviour there."""
        return run_value == v or (run_value == "n/a" and v in self.normal.get(k, ()))

    # ---------------------------------------------------------------- likelihood of what was observed
    def _lik_runs(self, runs, obs, meas):
        """log P(obs, meas | hypothesis): averaged over severity (each severity weighted equally), product over observations."""
        by_s = collections.defaultdict(list)
        for s, o, m in runs: by_s[s].append((o, m))
        per_s = []
        for s, rr in by_s.items():
            n = len(rr); lp = 0.0
            for k, v in obs.items():
                vals = [o.get(k, "n/a") for o, _ in rr]
                kcount = len(set(vals) | {v}) + 1
                p = (sum(self._same(k, x, v) for x in vals) + ALPHA) / (n + ALPHA * kcount)
                lp += math.log(max(FLOOR, p))
            for k, v in meas.items():
                if k in FIXED: continue
                xs = [m.get(k) for _, m in rr if isinstance(m.get(k), (int, float))]
                if not xs: continue
                hit = sum(abs(x - v) <= tol(k, v) for x in xs)
                lp += math.log(max(FLOOR, (hit + ALPHA) / (len(xs) + 2 * ALPHA)))
            per_s.append(lp)
        mx = max(per_s)
        return mx + math.log(sum(math.exp(x - mx) for x in per_s) / len(per_s))

    def rank(self, obs, meas=None, top=10):
        """Parts ranked by posterior (failure modes of one part are summed). Returns [(part, prob, best_mode, details)]."""
        meas = meas or {}
        L = {h: self._lik_runs(r, obs, meas) for h, r in self.runs.items()}
        mx = max(L.values()); post = {h: math.exp(l - mx) for h, l in L.items()}
        z = sum(post.values()); post = {h: p / z for h, p in post.items()}
        parts = collections.defaultdict(float); best = {}
        for (p, m), pr in post.items():
            parts[p] += pr
            if p not in best or pr > post[(p, best[p])]: best[p] = m
        out = sorted(parts.items(), key=lambda x: -x[1])[:top]
        return [(p or "healthy", round(pr, 4), best[p], self.explain((p, best[p]), obs, meas)) for p, pr in out]

    def explain(self, h, obs, meas):
        """Which observations the hypothesis reproduces (in at least half of its runs) and which it contradicts (in none)."""
        rr = self.runs[h]; agree, against = [], []
        for k, v in obs.items():
            f = sum(self._same(k, o.get(k, "n/a"), v) for _, o, _ in rr) / len(rr)
            (agree if f >= 0.5 else against if f == 0 else []).append(f"{k}={v}")
        for k, v in meas.items():
            if k in FIXED: continue
            xs = [m.get(k) for _, _, m in rr if isinstance(m.get(k), (int, float))]
            if not xs: continue
            f = sum(abs(x - v) <= tol(k, v) for x in xs) / len(xs)
            (agree if f >= 0.5 else against if f == 0 else []).append(f"{k}={v}")
        return {"reproduces": agree, "contradicts": against}

    # ---------------------------------------------------------------- the next check (active diagnosis)
    def next_check(self, obs, meas=None, candidates=None, top_h=8):
        """The observation slot or measurement whose answer is expected to reduce the uncertainty about the part most."""
        meas = meas or {}
        L = {h: self._lik_runs(r, obs, meas) for h, r in self.runs.items()}
        hs = sorted(L, key=lambda h: -L[h])[:top_h]; mx = L[hs[0]]
        w = {h: math.exp(L[h] - mx) for h in hs}; z = sum(w.values()); w = {h: x / z for h, x in w.items()}
        def H(pp):
            agg = collections.defaultdict(float)
            for h, x in pp.items(): agg[h[0]] += x
            return -sum(x * math.log(x) for x in agg.values() if x > 0)
        h0 = H(w); best = None
        slots = {k for h in hs for _, o, _ in self.runs[h] for k in o} - set(obs)
        mkeys = {k for h in hs for _, _, m in self.runs[h] for k, v in m.items() if isinstance(v, (int, float))} - set(meas) - FIXED
        for k in sorted(candidates or (slots | mkeys)):
            num = k in mkeys
            outcomes = collections.defaultdict(lambda: collections.defaultdict(float))
            for h in hs:
                rr = self.runs[h]
                for _, o, m in rr:
                    v = m.get(k) if num else o.get(k, "n/a")
                    if num:
                        if not isinstance(v, (int, float)): continue
                        v = round(v / (tol(k, v) * 2)) * tol(k, v) * 2       # bin numbers by twice the tolerance
                    outcomes[v][h] += w[h] / len(rr)
            exp_h = 0.0
            for v, ph in outcomes.items():
                pv = sum(ph.values())
                if pv > 0: exp_h += pv * H({h: x / pv for h, x in ph.items()})
            gain = h0 - exp_h
            if best is None or gain > best[1]: best = (k, round(gain, 3))
        return best


# ---------------------------------------------------------------- the observation vocabulary (for extraction from text)
MEAS_UNITS = {"hotend_actual_c": "hotend temperature reached while printing, C", "hotend_swing_c": "hotend temperature swing around target, C",
              "hotend_heater_ohm": "hotend heater resistance, ohm", "hotend_thermistor_ohm": "hotend thermistor resistance (cold), ohm",
              "fan_v": "voltage at the hotend fan, V", "extrude_act_mm": "filament actually fed when 100 mm are commanded, mm",
              "axis_act_mm": "real travel when 100 mm are commanded on X or Y, mm", "belt_a_hz": "belt A pluck frequency, Hz",
              "belt_b_hz": "belt B pluck frequency, Hz", "bed_actual_c": "bed temperature reached, C", "bed_heater_ohm": "bed heater resistance, ohm (99999 if open / OL)",
              "psu_v": "24 V supply voltage measured, V", "rail_5v_v": "5 V rail voltage measured, V",
              "hotend_cold_c": "hotend temperature shown when the printer is cold (room about 22 C), C", "bed_cold_c": "bed temperature shown when the printer is cold, C"}


def vocabulary():
    """slot -> allowed answers (the assistant's questions plus everything the twin can show)."""
    import sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
    from assistant_v2.questions import Q
    V = collections.defaultdict(set)
    for q in Q.values():
        if q.get("kind") == "choice": V[q["slot"]].update(q["options"])
    for p in [None] + PARTS:
        vp = VirtualPrinter(p, 0.6, 1); o, _ = vp.observations()
        for k, v in o.items(): V[k].add(v)
    for s in (0.3, 0.9):
        for p in PARTS:
            o, _ = VirtualPrinter(p, s, 2).observations()
            for k, v in o.items(): V[k].add(v)
    return {k: sorted(v) for k, v in V.items() if k not in ("what_happens",)}


# ---------------------------------------------------------------- machine log -> observations (log input)
LOG_ERRORS = ["Heater extruder not heating at expected rate", "Heater heater_bed not heating at expected rate", "ADC out of range",
              "Lost communication with MCU 'mcu'", "Timer too close", "mcu 'mcu': Unable to connect", "Endstop z still triggered after retract",
              "Move out of range", "Filament runout detected"]


def from_log(text):
    """klippy.log-style text -> (observations, measurements) in the twin's vocabulary. Fixed rules; never sees the answer."""
    import statistics
    obs, meas = {}, {}
    lines = text.splitlines()
    errs = [l[3:].strip() for l in lines if l.startswith("!! ")] + [l.strip() for l in lines if "Unable to connect" in l]
    found = next((e for x in errs for e in LOG_ERRORS if e.lower() in x.lower()), None)
    if "runout detected" in text.lower(): found = found or "Filament runout detected"
    if "no response from Klippy host" in text: found = found or "web interface does not load"
    power_lost = "(power lost)" in text
    if found: obs["error_message"] = found; obs["stop_type"] = "Klipper shows an error and shuts down" if "runout" not in found.lower() else "The print just pauses"
    elif not power_lost: obs["error_message"] = "none"
    if power_lost:
        obs["stop_type"] = "Everything goes off: lights, fans, Raspberry Pi"
        obs["restart"] = "Comes back on by itself after a moment" if "came back on" in text else "Stays off until I switch it on again"
    if "Lost communication" in (found or ""): obs["mcu_state"] = "Disconnects / 'Lost communication' during prints"
    if "Unable to connect" in (found or ""): obs["mcu_state"] = "'MCU unable to connect' at start"
    hot = [float(l.split("extruder: temp=")[1].split()[0]) for l in lines if "extruder: temp=" in l and "temp=ERR" not in l.split("heater_bed")[0]]
    bed = [float(l.split("heater_bed: temp=")[1].split()[0]) for l in lines if "heater_bed: temp=" in l and "temp=ERR" not in l.split("heater_bed")[1]]
    if hot:
        tail = hot[int(len(hot) * 0.6):] or hot
        spikes = any(abs(b - a) > 15 and abs(c - a) < 5 for a, b, c in zip(hot, hot[1:], hot[2:]))
        if spikes: obs["temp_behaviour"] = "Jumps suddenly (spikes or drops)"
        elif max(tail) > 150 and len(tail) >= 5 and statistics.pstdev(tail) > 2.5: obs["temp_behaviour"] = "Swings slowly up and down"
        elif max(hot) > 200: obs["temp_behaviour"] = "Steady at target"
        if max(hot) > 100: meas["hotend_actual_c"] = round(statistics.median(tail), 1)
    if bed and max(bed) > 30: meas["bed_actual_c"] = round(max(bed), 1)
    if hot: meas["hotend_cold_c"] = hot[0]
    if bed: meas["bed_cold_c"] = bed[0]
    if hot or bed:
        obs["cold_reading"] = "Far from room temperature" if abs(meas.get("hotend_cold_c", 22) - 22) > 8 or abs(meas.get("bed_cold_c", 22) - 22) > 8 else "Matches room temperature"
    return obs, meas
