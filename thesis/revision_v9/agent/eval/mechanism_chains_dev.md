# Mechanism chains (after Chain of Physics, Zhou et al. 2026), graph-only version: development-only test, 30 Nov 2026

Switch: F_MC=1 (off by default; default engine unchanged: held-out 54/101 first, 74/101 top 3).
Method: 24 physical effects (src/fmea/kb_effects.py) group the non-context symptoms that are consequences of the same
intermediate change (e.g. "the hotend loses heating power"). A failure mode that strongly produces one symptom of an
effect partly explains the effect's other symptoms: P'(s|m) = max(P(s|m), B x max P(s2|m) over the effect's other symptoms).
Protocol: development cases only (43); freeze and test on a new locked batch only if it beat the baseline. It did not.

Development (43): n, right first (lenient), right first (primary), top 3 (lenient), top 3 (primary)
- baseline:   43, 28, 20, 39, 35
- B = 0.05:   43, 27, 19, 39, 35
- B = 0.1:    43, 27, 19, 39, 35
- B = 0.2:    43, 23, 17, 39, 35
- B = 0.35:   43, 23, 19, 36, 32
- B = 0.5:    43, 24, 20, 36, 31
- B = 0.7:    43, 22, 19, 36, 30

Reason seen in the cases: spreading a mode's evidence to sibling symptoms blurs exactly the differences that separate
close parts (belts vs pulleys, hotend vs bed thermistor), so neighbours overtake the right part (P09, P06, P12).
The LLM version of Chain of Physics (one Qwen call per candidate, generating failure-to-observation chains) and the use of
the effects to write more discriminating checks were not tested.
