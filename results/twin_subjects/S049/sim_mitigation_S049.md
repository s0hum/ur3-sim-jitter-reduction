# Sim-in-the-loop jitter mitigation - S049

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.554; probsonly bal. acc 0.549; cmdonly bal. acc 0.473
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.761 | 99.1 | -2.68 | -17.2 | 39.6 | 0.70 | 57.3 | 17.7 | 3.4 | 16.0 | 1.87 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.752 | 9.2 | -2.12 | -9.9 | 34.0 | 0.74 | 46.5 | 12.5 | 5.9 | 11.4 | 2.34 | 0.0 |
| learned mitigator (this phase) | 0.690 | 3.2 | -1.71 | -6.7 | 32.3 | 0.87 | 36.8 | 4.5 | 1.5 | 6.8 | 2.63 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S049.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.763 | 131.3 | -2.68 | -17.6 | 39.6 | 0.70 | 57.3 | 17.7 | 3.4 | 16.0 | 1.87 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.751 | 12.0 | -2.12 | -9.9 | 34.3 | 0.74 | 46.9 | 12.6 | 4.9 | 11.4 | 2.32 | – |
| learned mitigator (this phase) | 0.690 | 4.3 | -1.71 | -6.7 | 32.3 | 0.87 | 36.8 | 4.5 | 1.5 | 6.8 | 2.63 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.762 | 106.6 | -2.68 | -17.3 | 39.6 | 0.70 | 57.3 | 17.7 | 3.4 | 16.0 | 1.87 | – |
| Butterworth command reducer only | 0.745 | 1.4 | -2.09 | -9.4 | 35.1 | 0.72 | 48.7 | 13.6 | 5.4 | 11.6 | 2.20 | – |
| learned: command history only | 0.743 | 0.3 | -1.76 | -6.8 | 26.4 | 0.78 | 33.6 | 7.2 | 3.9 | 8.2 | 2.76 | – |
| learned: decoder probs only | 0.693 | 0.3 | -1.69 | -6.7 | 31.2 | 0.83 | 37.4 | 6.2 | 1.0 | 6.3 | 2.41 | – |
| learned: probs + command (deployed) | 0.696 | 0.3 | -1.72 | -6.7 | 32.3 | 0.87 | 36.9 | 4.6 | 1.5 | 6.8 | 2.63 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S049.png)
