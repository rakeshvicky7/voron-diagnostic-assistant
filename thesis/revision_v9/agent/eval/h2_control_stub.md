# H2 control: component cards (C) vs the same facts as flat passages (CF)

Model qwen2.5:7b-instruct; 58 paired cases (Study 1 test set); both arms run in the same session. Pre-registration: eval/h2_control_prereg.md.

| Endpoint | C | CF | C only / CF only | exact McNemar p | CF - C (95% CI, Newcombe) |
|---|---|---|---|---|---|
| **Top-3, primary only (primary endpoint)** | 22/58 | 21/58 | 10 / 9 | 1.000 | -1.7 pts (-16.0 to +12.7) |
| Top-3 with accepted alternatives | 32/58 | 34/58 | 8 / 10 | 0.815 | +3.4 pts (-10.6 to +17.2) |
| Top-1 (primary) | 11/58 | 11/58 | 3 / 3 | 1.000 | +0.0 pts (-8.9 to +8.9) |

Answers without a valid component id: C 0, CF 0.

Reading: a difference near zero means that, with identical content, organising the facts by component did not change accuracy;
a clear advantage for C would support H2 (structure matters beyond content).
