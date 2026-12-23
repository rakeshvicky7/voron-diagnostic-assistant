"""Mechanism layer (experiment, after Chain of Physics, Zhou et al. 2026): failure mode -> physical effect -> symptoms.

Each effect is an intermediate physical change in the machine (for example "the hotend loses heating power").
Symptoms that are observable consequences of the same effect are grouped. A failure mode that produces one symptom
of an effect strongly is assumed to produce the effect, and therefore partly explains the effect's other symptoms.
Authored by the assistant from the symptom definitions (kb_symptoms.py); context symptoms are not grouped.
"""
EFFECTS = {
 "mains_power_lost":     ("AC power to the supply is interrupted", ["all_power_off", "comes_back_on", "stays_dead", "cord_sensitive", "psu_led_off", "burn_smell"]),
 "dc_power_drop":        ("the 24 V supply to the board sags or breaks", ["all_power_off", "board_led_off", "tug_resets", "lost_comm", "burn_smell"]),
 "host_failure":         ("the host computer stops serving Klipper", ["web_dead", "pi_reboots", "timer_close", "lost_comm", "unable_connect"]),
 "mcu_link_lost":        ("the host-to-board link fails", ["lost_comm", "unable_connect", "board_missing", "timer_close"]),
 "config_wrong":         ("a configuration value does not match the hardware", ["cfg_error", "move_range", "rotdist_wrong", "z_offset_wrong", "pid_osc", "home_anywhere"]),
 "hotend_heat_lost":     ("the hotend receives less heating power than needed", ["hot_not_heat", "drop_part_fan", "heater_open", "pid_osc"]),
 "hotend_sense_wrong":   ("the hotend temperature signal is wrong", ["hot_spikes", "adc_error", "temp_off_room", "temp_moves_head", "therm_open"]),
 "bed_heat_lost":        ("the bed receives less heating power than needed", ["bed_not_heat", "bed_cold_stuck", "fuse_open", "heater_open"]),
 "bed_sense_wrong":      ("the bed temperature signal is wrong", ["bed_temp_jumps", "adc_error", "therm_open", "temp_off_room"]),
 "toolhead_supply_lost": ("power or signals to the toolhead are interrupted", ["toolhead_all_dead", "fan_stutter", "temp_moves_head", "hot_spikes", "hotend_fan_stop"]),
 "heatsink_too_hot":     ("the cold zone above the heatbreak overheats", ["hotend_fan_stop", "stops_midprint", "swollen_end", "clicking"]),
 "part_cooling_lost":    ("the printed part is not cooled", ["part_fan_stop", "overhang_droop"]),
 "fan_mechanical":       ("a fan is mechanically damaged", ["fan_noise", "fan_stutter"]),
 "feed_force_low":       ("the extruder cannot push the filament with enough force", ["grinding_fil", "clicking", "under_extrusion", "click_slow", "motor_hot"]),
 "flow_blocked":         ("the filament path is partly or fully blocked", ["no_extrusion", "clicking", "hard_push", "curl_extrude", "under_extrusion", "leak_top"]),
 "melt_limit":           ("the hotend cannot melt as fast as demanded", ["under_extrusion", "worse_fast", "clicking"]),
 "material_bad":         ("the filament itself is poor (wet, wrong size, snagging)", ["popping", "stringing", "spool_snag", "fil_diameter"]),
 "extruder_drive_dead":  ("the extruder motor does not turn", ["motor_dead", "no_extrusion"]),
 "xy_steps_lost":        ("an A/B motor loses steps", ["layer_shift", "shift_diag", "shift_x", "shift_y", "motor_hot_xy", "slower_fixes", "xy_clunk", "homing_jump"]),
 "xy_transmission_slack":("motion between motor and toolhead is lost in belts or pulleys", ["belt_slack", "belt_climb", "pulley_marks", "ringing", "skew", "dim_wrong", "shift_same_height", "knock_direction"]),
 "xy_friction":          ("the X/Y motion has too much friction", ["rough_x", "rough_y", "xy_grind", "xy_squeak"]),
 "z_drive_fault":        ("the Z drive does not move the bed correctly", ["z_no_move", "z_noise", "z_bind", "z_banding", "z_crash"]),
 "z_reference_wrong":    ("the Z zero reference is wrong or unstable", ["z_early", "z_crash", "endstop_moves", "fl_varies", "fl_squish", "fl_high"]),
 "bed_plane_wrong":      ("the bed surface is not flat, level or rigid", ["fl_one_side", "bed_wobble", "bed_corner_soft", "warp_corners", "fl_varies"]),
}
