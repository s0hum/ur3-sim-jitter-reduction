# Sim-in-the-loop jitter mitigation - S077

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.190; probsonly bal. acc 0.192; cmdonly bal. acc 0.225
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.133 | 162.9 | -2.61 | -17.6 | 15.0 | 0.20 | 75.8 | 60.7 | 8.3 | 40.5 | 0.62 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 1.030 | 28.4 | -2.41 | -13.1 | 11.5 | 0.20 | 57.3 | 45.8 | 7.8 | 10.2 | 0.63 | 0.0 |
| learned mitigator (this phase) | 0.780 | 31.2 | -2.70 | -14.5 | 2.4 | 0.21 | 14.2 | 11.8 | 10.2 | 10.4 | 1.54 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S077.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.136 | 215.9 | -2.60 | -17.8 | 15.0 | 0.20 | 75.8 | 60.7 | 8.3 | 40.5 | 0.62 | – |
| Butterworth reducer + decision filter (Phase 5) | 1.030 | 37.6 | -2.41 | -13.3 | 11.5 | 0.20 | 57.3 | 45.9 | 7.8 | 10.2 | 0.61 | – |
| learned mitigator (this phase) | 0.780 | 41.1 | -2.71 | -14.8 | 2.4 | 0.21 | 14.2 | 11.8 | 10.2 | 10.4 | 1.54 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.134 | 175.2 | -2.61 | -17.5 | 15.0 | 0.20 | 75.8 | 60.7 | 8.3 | 40.5 | 0.62 | – |
| Butterworth command reducer only | 1.082 | 3.9 | -2.50 | -13.3 | 13.0 | 0.19 | 67.2 | 54.2 | 23.4 | 29.1 | 0.51 | – |
| learned: command history only | 1.148 | 10.4 | -2.73 | -14.4 | 16.1 | 0.20 | 81.8 | 65.7 | 19.0 | 34.7 | 0.85 | – |
| learned: decoder probs only | 0.812 | 4.2 | -2.15 | -12.6 | 6.9 | 0.29 | 23.3 | 16.4 | 7.3 | 1.5 | 0.78 | – |
| learned: probs + command (deployed) | 0.935 | 4.9 | -2.29 | -12.6 | 7.5 | 0.20 | 38.0 | 30.6 | 9.8 | 6.1 | 1.63 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S077.png)
