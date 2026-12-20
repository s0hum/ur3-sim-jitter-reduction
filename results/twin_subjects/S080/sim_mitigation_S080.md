# Sim-in-the-loop jitter mitigation - S080

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.203; probsonly bal. acc 0.239; cmdonly bal. acc 0.249
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.928 | 112.5 | -2.98 | -17.5 | 12.5 | 0.34 | 47.0 | 34.5 | 6.8 | 21.8 | 2.63 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.897 | 27.7 | -2.10 | -12.9 | 10.3 | 0.36 | 40.2 | 29.9 | 11.2 | 11.9 | 2.54 | 0.0 |
| learned mitigator (this phase) | 0.989 | 32.5 | -2.55 | -15.7 | 8.6 | 0.23 | 55.4 | 46.9 | 21.5 | 22.8 | 0.67 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S080.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.930 | 149.1 | -3.06 | -18.0 | 12.5 | 0.34 | 47.0 | 34.5 | 6.8 | 21.8 | 2.63 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.897 | 36.7 | -2.10 | -13.1 | 10.4 | 0.36 | 40.5 | 30.2 | 9.8 | 11.9 | 2.53 | – |
| learned mitigator (this phase) | 0.990 | 42.5 | -2.59 | -16.0 | 8.6 | 0.24 | 55.5 | 46.9 | 21.5 | 22.8 | 0.67 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.929 | 121.1 | -2.98 | -17.6 | 12.5 | 0.34 | 47.0 | 34.5 | 6.8 | 21.8 | 2.63 | – |
| Butterworth command reducer only | 0.887 | 1.6 | -2.18 | -10.7 | 10.8 | 0.38 | 39.8 | 29.0 | 10.7 | 13.1 | 2.59 | – |
| learned: command history only | 1.087 | 10.5 | -2.68 | -13.2 | 18.1 | 0.21 | 86.1 | 68.0 | 28.8 | 29.1 | 0.00 | – |
| learned: decoder probs only | 1.134 | 7.0 | -2.49 | -9.8 | 18.4 | 0.20 | 91.2 | 72.8 | 15.1 | 12.4 | 0.60 | – |
| learned: probs + command (deployed) | 1.126 | 8.5 | -2.61 | -11.7 | 16.9 | 0.19 | 89.7 | 72.8 | 19.0 | 22.1 | 0.67 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S080.png)
