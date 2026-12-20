# Sim-in-the-loop jitter mitigation - S014

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.174; probsonly bal. acc 0.175; cmdonly bal. acc 0.223
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.073 | 132.3 | -2.94 | -17.5 | 18.2 | 0.26 | 68.5 | 50.2 | 8.8 | 25.7 | 1.06 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 1.000 | 31.4 | -2.62 | -13.9 | 14.6 | 0.28 | 53.4 | 38.8 | 14.6 | 15.3 | 1.14 | 0.0 |
| learned mitigator (this phase) | 0.805 | 19.8 | -2.64 | -13.3 | 5.0 | 0.21 | 23.0 | 18.1 | 12.2 | 11.4 | 0.50 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S014.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.075 | 175.3 | -2.90 | -17.9 | 18.2 | 0.26 | 68.5 | 50.2 | 8.8 | 25.7 | 1.06 | – |
| Butterworth reducer + decision filter (Phase 5) | 1.000 | 41.7 | -2.62 | -14.1 | 14.7 | 0.29 | 53.6 | 39.0 | 13.2 | 15.3 | 1.12 | – |
| learned mitigator (this phase) | 0.805 | 25.9 | -2.65 | -13.5 | 5.0 | 0.21 | 23.0 | 18.1 | 12.2 | 11.4 | 0.50 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.073 | 142.3 | -2.93 | -17.4 | 18.2 | 0.26 | 68.5 | 50.2 | 8.8 | 25.7 | 1.06 | – |
| Butterworth command reducer only | 1.013 | 1.8 | -2.56 | -11.4 | 15.8 | 0.27 | 58.5 | 42.7 | 16.1 | 17.7 | 0.65 | – |
| learned: command history only | 1.133 | 9.2 | -2.79 | -14.0 | 18.4 | 0.23 | 77.6 | 59.2 | 20.5 | 31.5 | 1.23 | – |
| learned: decoder probs only | 0.759 | 3.1 | -1.66 | -12.2 | 2.5 | 0.27 | 10.0 | 7.5 | 4.4 | 2.2 | 1.51 | – |
| learned: probs + command (deployed) | 0.855 | 6.1 | -2.62 | -12.7 | 9.8 | 0.28 | 36.1 | 26.3 | 13.2 | 13.8 | 0.48 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S014.png)
