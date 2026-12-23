# Test batch H (H40-H71): collection and lock record

- Collected 26 Nov 2026 from public solved threads (forum.vorondesign.com: Voron Zero section 13, other sections 8; klipper.discourse.group 11).
- Rule: a specific cause found AND the fix confirmed by the poster or another user; the same failure must be possible on a Voron 0.2;
  source not used in any earlier case set; opener paraphrased, without cause or fix.
- Review: the author (RR) delegated the case-by-case review to Claude. All 32 drafts were kept. Two answer sets were widened for
  consistency with how heat creep is modelled: H44 (PLA in a hot enclosure) accepts filament_material, heatbreak_ptfe, hotend_fan;
  H51 (heat creep from a hot chamber) accepts heatbreak_ptfe, hotend_fan.
- Locked before any model or rule was run on it: sha256 b9b7f80aaa42f02f61ad7667c956ac341b390a7a0a524b327e35dff74e33a97d (data/heldout_cases_batch6.lock).
- Gaps: no Z-axis, bed heater/thermistor, nozzle, hotend thermistor or hotend fan cases.
- Use: run ONCE, after the improvements (knowledge rules, intent check) are frozen on the development cases.
