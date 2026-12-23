# Case-level analysis: why a weaker configuration sometimes wins a case the stronger one loses

Date: 12 December 2026. No new model runs; only saved outputs were used.
Scripts: `load.py`, `an.py` (this folder). Full case lists: `discordant_cases.md`.
Gold labels taken from the `primary`/`ok` columns of the saved results files. Exact scoring (primary part ranked first).

## What was compared (18 comparisons, 177 "weaker right / stronger wrong" instances)

| Comparison | Cases | Weaker-only | Stronger-only |
|---|---|---|---|
| M5 failure model vs M7 Qwen3.5 27B three-step (held-out) | 101 | 14 | 22 |
| Qwen 2.5 32B vs Qwen3.5 27B three-step (held-out) | 101 | 11 | 13 |
| Three-step vs single call, Qwen3.5 27B (held-out) | 101 | 11 | 15 |
| M7 vs M7 + simulated log | 101 | 11 | 22 |
| M7 vs M7 + retrieved repair cases | 101 | 9 | 19 |
| Qwen3.5 27B single call vs Gemini 3.5 Flash Lite (all) | 144 | 7 | 20 |
| Nemotron 3 Ultra vs Gemini (all) | 144 | 9 | 22 |
| Nemotron initial vs + owner observations | 86 | 3 | 15 |
| Gemini initial vs + owner observations | 85 | 9 | 6 |
| Qwen3.5 9B vs 27B (development) | 43 | 6 | 9 |
| Qwen3.5 35B-A3B vs 27B (development) | 43 | 3 | 9 |
| Single call vs three-step (development) | 43 | 5 | 6 |
| Without knowledge pack vs with pack (development) | 43 | 3 | 6 |
| Evidence labels vs reference (development) | 43 | 6 | 9 |
| Study 1 M1–M4 (Qwen 2.5 7B) | 58 | see `../transition_analysis_M1_M4.md` | |

All counts reproduce the thesis figures (M5 28, Qwen 2.5 32B 34, M7 36, +log 47, +cases 46, Nemotron 31→43 on 86, reference 22/43, 9B 19, 35B-A3B 16, single call 21, no pack 19, evidence labels 19).

## Finding 1 — the "weak wins" are near misses by the stronger configuration, not knowledge it lacked

Across the 177 instances, the stronger configuration still had the confirmed part at rank 2 in 109 (62%) and within its first three in 141 (80%).
Its own first choice was an accepted alternative in 57 (32%) and another part of the same subsystem in 49 (28%).
So the stronger configuration usually knew the part; it lost the ordering between two or three plausible neighbours.
This matches the funnel result already in the thesis (91% of held-out cases had the part among the candidates; the loss is in choosing).

## Finding 2 — the cases are ambiguous reports, so wins and losses swap between configurations

- 76 different cases appear as a weak-only win at least once; 27 appear three or more times (e.g. H10, R23, R16, H34, H48, H45, R14).
- On the 101 held-out cases, of six first-report configurations (M5, Qwen 2.5 32B, M7, single call, Gemini, Nemotron), all six were right on only 6 cases, none on 33, exactly one on 16.
- Where the AI evidence coding exists, most weak-win cases were coded "M" (the report fits several parts): e.g. M5 vs M7 5 M / 1 E; Gemini vs Qwen 8 M / 3 E.
- Reading: on these reports, which configuration wins is close to a coin flip between plausible parts; the report lacks the separating observation.

## Finding 3 — each configuration has a default part, and some weak wins are its default happening to be right

| Configuration (held-out) | Most frequent first choice | Times chosen | Actually that part |
|---|---|---|---|
| M7 Qwen3.5 27B three-step | toolhead cable (umbilical wiring) | 19 | 6 (11 accepted) |
| M7 + simulated log | toolhead cable | 23 | 10 (15 accepted) |
| Single call Qwen3.5 27B | XY belts | 17 | 1 (only 2 belt faults in the set) |
| Qwen 2.5 32B | firmware configuration | 16 | 4 |
| Nemotron | firmware configuration | 14 | 7 |
| M5 failure model | spread (z_endstop, configuration 8 each) | — | — |

In 65 of the 177 instances (37%), the weaker configuration's correct answer was one of its own three most frequent choices. Example: in 10 of the 20 cases Qwen won over Gemini, Qwen's correct pick was its default (belts, cable or configuration). Part of the "weak wins" is therefore a bias that happened to match, not better diagnosis.

## Finding 4 — language models drift upstream; the failure model stays with the named part

- M5 beat M7 on reports that name or closely point to one part: host computer (H17, H27, H38), bed thermal fuse (H12), runout sensor (R15), part-cooling fan (H68). M7 moved to the supply, board or cable feeding that part (power_supply, controller_board, umbilical_wiring).
- The same upstream drift appears when evidence is added: with the simulated log, 7 of the 11 lost cases moved to the toolhead cable (C23, H10, H34, H40, H58, …). Log lines about heater or sensor errors pull the model to the wiring.
- With owner observations, Gemini's 9 losses moved mainly to accepted alternatives (5) and the cable or configuration (3).
- Reading: the language model reasons "what could cause this part to misbehave" and prefers a shared upstream cause; the failure model maps the symptom words directly. Neither is right in general, which is why they win different cases.

## Finding 5 — self-critique is the clearest single mechanism behind three-step losses

Where coded (cause coding of first-place misses, AI single-rater):
- M5 vs M7: 6 of M7's 14 losses were caused by its self-critique moving the correct part down (5 missing information, 2 extraction, 1 reasoning).
- Development set, cases where a simpler variant was right and the three-step reference wrong: critique caused 3 of 3 (no pack), 4 of 5 (single call), 2 of 3 (35B-A3B), 2 of 6 (9B), 2 of 6 (evidence labels).
- Example R23: the critique introduced "loose Z pulley grub screw" and mapped it to the XY pulleys, displacing the correct Z motor/lead screw.
- Reading: the "stronger" three-step procedure loses several cases to its own critique step, which explains why a single call matched or beat it.

## Finding 6 — bigger or newer models lose few cases, and those are also neighbours

- 35B-A3B and 9B versus 27B: the 27B losses were mostly critique (above) or neighbour parts.
- Gemini versus Nemotron: in 18 of Gemini's 22 losses to Nemotron, Gemini had the confirmed part second.
- So model capacity changes which of two plausible parts comes first more than whether the part is found.

## What this adds to the thesis (for later planning)

- Explains why aggregate differences are small and non-significant: wins and losses are mostly swaps on ambiguous reports.
- Gives concrete mechanisms (default-part bias, upstream drift, self-critique displacement, log-induced cable drift) instead of counts only.
- Supports the existing conclusions (loss is in choosing between candidates; additional separating observations matter) with case evidence.
- Caveats: evidence coding is single-rater AI (kappa with the automatic rater 0.17); categories of "relation" are rule-based on a component-to-subsystem map written for this analysis; exploratory.
