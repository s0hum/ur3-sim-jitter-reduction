# Sim-in-the-loop jitter mitigation - S082

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.165; probsonly bal. acc 0.170; cmdonly bal. acc 0.236
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.034 | 147.6 | -2.56 | -17.2 | 17.9 | 0.26 | 69.7 | 51.8 | 13.2 | 34.4 | 2.18 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.976 | 28.3 | -2.29 | -11.8 | 13.5 | 0.22 | 57.9 | 44.4 | 10.7 | 14.5 | 1.19 | 0.0 |
| learned mitigator (this phase) | 0.788 | 16.3 | -2.83 | -13.5 | 1.6 | 0.07 | 15.9 | 14.3 | 6.8 | 4.6 | 2.87 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S082.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.037 | 195.6 | -2.61 | -17.8 | 17.9 | 0.26 | 69.7 | 51.8 | 13.2 | 34.4 | 2.18 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.977 | 37.5 | -2.30 | -11.9 | 13.6 | 0.22 | 58.2 | 44.6 | 8.3 | 14.5 | 1.18 | – |
| learned mitigator (this phase) | 0.788 | 21.2 | -2.82 | -13.6 | 1.6 | 0.07 | 15.9 | 14.2 | 6.8 | 4.6 | 2.87 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.034 | 158.7 | -2.55 | -17.1 | 17.9 | 0.26 | 69.7 | 51.8 | 13.2 | 34.4 | 2.18 | – |
| Butterworth command reducer only | 0.969 | 2.1 | -2.29 | -11.1 | 15.5 | 0.25 | 62.1 | 46.6 | 17.1 | 23.0 | 2.21 | – |
| learned: command history only | 1.051 | 10.9 | -3.02 | -14.2 | 10.3 | 0.17 | 67.3 | 56.9 | 29.3 | 34.2 | 2.41 | – |
| learned: decoder probs only | 0.802 | 4.3 | -1.91 | -12.7 | 1.3 | 0.04 | 23.7 | 22.4 | 5.4 | 3.6 | 3.06 | – |
| learned: probs + command (deployed) | 0.881 | 5.8 | -2.82 | -12.6 | 1.9 | 0.05 | 35.2 | 33.3 | 12.7 | 6.3 | 2.50 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S082.png)
