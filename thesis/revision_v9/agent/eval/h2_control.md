# H2 control: component cards (C) vs the same facts as flat passages (CF)

Model qwen2.5:7b-instruct; 58 paired cases (Study 1 test set); both arms run in the same session. Pre-registration: eval/h2_control_prereg.md.

| Endpoint | C | CF | C only / CF only | exact McNemar p | CF - C (95% CI, Newcombe) |
|---|---|---|---|---|---|
| **Top-3, primary only (primary endpoint)** | 33/58 | 29/58 | 8 / 4 | 0.388 | -6.9 pts (-17.9 to +4.5) |
| Top-3 with accepted alternatives | 45/58 | 47/58 | 5 / 7 | 0.774 | +3.4 pts (-8.4 to +15.3) |
| Top-1 (primary) | 19/58 | 20/58 | 5 / 6 | 1.000 | +1.7 pts (-9.3 to +12.7) |

Answers without a valid component id: C 0, CF 0.

Reading: a difference near zero means that, with identical content, organising the facts by component did not change accuracy;
a clear advantage for C would support H2 (structure matters beyond content).
