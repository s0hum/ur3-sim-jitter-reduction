# Sim-in-the-loop jitter mitigation - S039

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.230; probsonly bal. acc 0.255; cmdonly bal. acc 0.207
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.137 | 141.3 | -2.74 | -17.5 | 14.5 | 0.18 | 78.1 | 63.7 | 17.1 | 33.7 | 1.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.939 | 19.7 | -2.24 | -9.4 | 12.3 | 0.28 | 44.5 | 32.2 | 3.9 | 7.5 | 0.45 | 0.0 |
| learned mitigator (this phase) | 0.925 | 23.5 | -1.96 | -11.1 | 6.9 | 0.15 | 44.6 | 37.7 | 7.8 | 7.8 | 0.72 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S039.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.140 | 187.3 | -2.75 | -18.3 | 14.5 | 0.18 | 78.1 | 63.7 | 17.1 | 33.7 | 1.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.939 | 26.1 | -2.24 | -9.6 | 12.3 | 0.28 | 44.6 | 32.3 | 3.9 | 7.5 | 0.45 | – |
| learned mitigator (this phase) | 0.925 | 31.1 | -1.96 | -11.4 | 6.9 | 0.15 | 44.6 | 37.7 | 7.8 | 7.8 | 0.71 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.138 | 152.0 | -2.74 | -17.5 | 14.5 | 0.18 | 78.2 | 63.7 | 17.1 | 33.7 | 1.75 | – |
| Butterworth command reducer only | 1.033 | 0.5 | -2.10 | -8.7 | 12.0 | 0.18 | 68.3 | 56.2 | 12.7 | 17.0 | 0.00 | – |
| learned: command history only | 0.766 | 0.3 | -2.02 | -8.3 | 2.7 | 0.29 | 8.1 | 5.4 | 3.4 | 1.9 | 2.19 | – |
| learned: decoder probs only | 0.973 | 0.3 | -1.91 | -6.6 | 13.3 | 0.27 | 52.7 | 39.4 | 4.9 | 4.1 | 0.15 | – |
| learned: probs + command (deployed) | 0.980 | 0.4 | -2.18 | -7.2 | 13.1 | 0.23 | 57.7 | 44.6 | 6.8 | 6.5 | 0.23 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S039.png)
