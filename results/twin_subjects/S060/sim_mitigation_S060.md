# Sim-in-the-loop jitter mitigation - S060

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.390; probsonly bal. acc 0.413; cmdonly bal. acc 0.246
- output: hard, threshold 0.6, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.883 | 123.2 | -2.47 | -17.4 | 33.1 | 0.60 | 56.6 | 23.5 | 8.8 | 25.2 | 1.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.816 | 29.7 | -2.25 | -13.0 | 28.5 | 0.65 | 42.1 | 13.6 | 15.6 | 15.5 | 2.21 | 0.0 |
| learned mitigator (this phase) | 0.743 | 9.8 | -1.79 | -8.7 | 22.7 | 0.73 | 31.4 | 8.7 | 2.0 | 5.3 | 1.29 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S060.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.885 | 163.3 | -2.51 | -17.7 | 33.1 | 0.60 | 56.6 | 23.5 | 8.8 | 25.2 | 1.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.816 | 39.4 | -2.25 | -13.2 | 28.7 | 0.65 | 42.4 | 13.7 | 15.1 | 15.5 | 2.19 | – |
| learned mitigator (this phase) | 0.743 | 13.0 | -1.79 | -8.8 | 22.7 | 0.72 | 31.5 | 8.8 | 2.0 | 5.3 | 1.28 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.883 | 132.5 | -2.47 | -17.4 | 33.1 | 0.60 | 56.6 | 23.5 | 8.8 | 25.2 | 1.75 | – |
| Butterworth command reducer only | 0.829 | 1.7 | -2.11 | -10.6 | 28.9 | 0.60 | 48.3 | 19.3 | 14.1 | 18.4 | 2.23 | – |
| learned: command history only | 0.706 | 0.1 | -2.02 | -8.2 | 1.7 | 1.00 | 1.7 | 0.0 | 1.0 | 0.0 | 3.06 | – |
| learned: decoder probs only | 0.702 | 0.2 | -1.86 | -7.6 | 16.7 | 0.96 | 17.9 | 1.2 | 1.5 | 1.9 | 2.20 | – |
| learned: probs + command (deployed) | 0.712 | 0.3 | -1.76 | -8.0 | 22.8 | 0.86 | 28.7 | 5.8 | 2.0 | 3.9 | 1.74 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S060.png)
