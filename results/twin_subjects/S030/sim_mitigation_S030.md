# Sim-in-the-loop jitter mitigation - S030

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.228; probsonly bal. acc 0.250; cmdonly bal. acc 0.204
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.897 | 131.7 | -2.35 | -17.2 | 23.0 | 0.51 | 54.2 | 31.2 | 10.4 | 29.3 | 0.94 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.848 | 21.3 | -1.86 | -10.0 | 8.6 | 0.37 | 29.2 | 20.6 | 2.4 | 4.3 | 2.04 | 0.0 |
| learned mitigator (this phase) | 0.809 | 24.1 | -2.63 | -11.1 | 12.6 | 0.36 | 33.5 | 20.9 | 12.8 | 10.6 | 1.36 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S030.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.900 | 174.6 | -2.60 | -17.8 | 23.0 | 0.51 | 54.2 | 31.2 | 10.4 | 29.3 | 0.94 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.847 | 28.2 | -1.86 | -10.2 | 8.6 | 0.37 | 29.2 | 20.6 | 2.4 | 4.3 | 2.04 | – |
| learned mitigator (this phase) | 0.809 | 31.9 | -2.63 | -11.3 | 12.6 | 0.36 | 33.5 | 21.0 | 12.8 | 10.6 | 1.36 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.898 | 141.6 | -2.35 | -17.1 | 23.0 | 0.51 | 54.2 | 31.2 | 10.4 | 29.3 | 0.94 | – |
| Butterworth command reducer only | 0.830 | 1.1 | -2.12 | -10.1 | 16.5 | 0.51 | 39.8 | 23.3 | 9.0 | 14.4 | 1.56 | – |
| learned: command history only | 0.841 | 0.3 | -1.97 | -8.2 | 5.4 | 0.17 | 25.3 | 19.9 | 8.5 | 5.8 | 0.15 | – |
| learned: decoder probs only | 0.982 | 0.4 | -2.18 | -5.9 | 31.8 | 0.41 | 76.8 | 44.9 | 10.9 | 10.6 | 1.29 | – |
| learned: probs + command (deployed) | 0.913 | 0.4 | -2.18 | -8.0 | 22.4 | 0.41 | 55.6 | 33.2 | 11.4 | 11.5 | 1.33 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S030.png)
