# Sim-in-the-loop jitter mitigation - S057

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.599; probsonly bal. acc 0.595; cmdonly bal. acc 0.489
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.702 | 101.3 | -2.53 | -17.4 | 41.7 | 0.75 | 55.8 | 14.1 | 8.4 | 16.2 | 1.12 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.669 | 25.3 | -2.03 | -12.1 | 35.7 | 0.83 | 43.6 | 7.9 | 3.3 | 7.4 | 1.71 | 0.0 |
| learned mitigator (this phase) | 0.673 | 8.9 | -1.76 | -9.1 | 23.1 | 0.69 | 30.5 | 7.5 | 1.4 | 5.2 | 2.12 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S057.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.704 | 134.3 | -2.53 | -17.8 | 41.7 | 0.75 | 55.8 | 14.1 | 8.4 | 16.2 | 1.12 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.669 | 33.6 | -2.03 | -12.4 | 36.0 | 0.82 | 44.0 | 8.0 | 3.3 | 7.4 | 1.69 | – |
| learned mitigator (this phase) | 0.672 | 11.8 | -1.76 | -9.1 | 23.1 | 0.69 | 30.6 | 7.4 | 1.4 | 5.2 | 2.11 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.702 | 109.0 | -2.53 | -17.5 | 41.7 | 0.75 | 55.8 | 14.1 | 8.4 | 16.2 | 1.12 | – |
| Butterworth command reducer only | 0.669 | 1.4 | -1.97 | -10.0 | 38.7 | 0.79 | 49.6 | 10.9 | 7.0 | 9.3 | 1.45 | – |
| learned: command history only | 0.674 | 0.1 | -1.79 | -6.5 | 15.0 | 0.76 | 19.7 | 4.7 | 0.9 | 3.6 | 2.91 | – |
| learned: decoder probs only | 0.646 | 0.2 | -1.86 | -7.2 | 22.1 | 0.83 | 25.1 | 3.1 | 1.9 | 3.1 | 2.51 | – |
| learned: probs + command (deployed) | 0.679 | 0.2 | -1.76 | -7.9 | 22.5 | 0.68 | 30.7 | 8.3 | 2.3 | 5.0 | 2.08 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S057.png)
