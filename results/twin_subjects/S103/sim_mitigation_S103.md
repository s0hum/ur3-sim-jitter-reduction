# Sim-in-the-loop jitter mitigation - S103

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.389; probsonly bal. acc 0.412; cmdonly bal. acc 0.371
- output: hard, threshold 0.4, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.841 | 120.6 | -2.72 | -17.4 | 45.6 | 0.71 | 64.2 | 18.6 | 12.1 | 23.9 | 0.38 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.763 | 24.6 | -2.30 | -11.4 | 42.6 | 0.76 | 55.6 | 13.1 | 15.9 | 14.6 | 1.02 | 0.0 |
| learned mitigator (this phase) | 0.753 | 25.3 | -2.25 | -12.0 | 28.9 | 0.61 | 40.6 | 11.7 | 7.9 | 7.2 | 1.12 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S103.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.844 | 160.0 | -2.72 | -17.8 | 45.6 | 0.71 | 64.2 | 18.6 | 12.1 | 23.9 | 0.38 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.763 | 32.6 | -2.30 | -11.6 | 42.7 | 0.76 | 55.8 | 13.1 | 15.4 | 14.6 | 1.01 | – |
| learned mitigator (this phase) | 0.753 | 33.5 | -2.25 | -12.2 | 28.9 | 0.61 | 40.6 | 11.7 | 7.9 | 7.2 | 1.11 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.842 | 129.8 | -2.73 | -17.3 | 45.6 | 0.71 | 64.2 | 18.6 | 12.1 | 23.9 | 0.38 | – |
| Butterworth command reducer only | 0.787 | 1.7 | -2.28 | -10.1 | 45.2 | 0.73 | 61.3 | 16.2 | 14.9 | 16.0 | 0.65 | – |
| learned: command history only | 0.740 | 0.7 | -2.24 | -7.8 | 39.7 | 0.78 | 49.6 | 10.0 | 9.8 | 8.8 | 0.90 | – |
| learned: decoder probs only | 0.795 | 0.6 | -2.13 | -6.6 | 42.5 | 0.70 | 59.0 | 16.6 | 10.3 | 6.7 | 0.86 | – |
| learned: probs + command (deployed) | 0.794 | 0.6 | -2.14 | -7.2 | 43.7 | 0.74 | 57.2 | 13.4 | 10.3 | 7.4 | 0.96 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S103.png)
