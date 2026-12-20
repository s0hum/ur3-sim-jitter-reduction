# Sim-in-the-loop jitter mitigation - S079

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.194; probsonly bal. acc 0.194; cmdonly bal. acc 0.229
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.996 | 145.3 | -3.08 | -17.6 | 26.0 | 0.43 | 60.0 | 34.0 | 13.5 | 31.5 | 0.43 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.840 | 20.8 | -2.45 | -10.9 | 30.8 | 0.64 | 48.4 | 17.5 | 7.9 | 6.9 | 0.24 | 0.0 |
| learned mitigator (this phase) | 0.716 | 10.4 | -2.98 | -14.2 | 1.2 | 0.33 | 3.1 | 2.0 | 2.8 | 0.7 | 1.76 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S079.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.999 | 192.6 | -3.25 | -18.5 | 26.0 | 0.43 | 60.0 | 34.0 | 13.5 | 31.5 | 0.43 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.840 | 27.6 | -2.44 | -11.1 | 30.9 | 0.64 | 48.5 | 17.6 | 7.9 | 6.9 | 0.24 | – |
| learned mitigator (this phase) | 0.716 | 13.7 | -3.00 | -14.5 | 1.2 | 0.33 | 3.1 | 2.0 | 2.8 | 0.7 | 1.76 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.996 | 156.3 | -3.08 | -17.6 | 26.0 | 0.43 | 60.0 | 34.0 | 13.5 | 31.5 | 0.43 | – |
| Butterworth command reducer only | 0.918 | 2.0 | -2.46 | -11.2 | 24.6 | 0.46 | 53.7 | 29.1 | 18.2 | 19.1 | 0.29 | – |
| learned: command history only | 1.146 | 9.7 | -2.82 | -11.9 | 20.4 | 0.25 | 80.6 | 60.2 | 17.7 | 37.2 | 0.87 | – |
| learned: decoder probs only | 0.697 | 0.5 | -1.56 | -inf | 0.6 | 1.00 | 0.6 | 0.0 | 0.5 | 0.0 | 0.00 | – |
| learned: probs + command (deployed) | 0.737 | 3.3 | -1.92 | -12.3 | 2.3 | 0.44 | 5.3 | 3.0 | 5.6 | 1.0 | 0.91 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S079.png)
