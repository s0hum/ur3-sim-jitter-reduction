# Sim-in-the-loop jitter mitigation - S022

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.441; probsonly bal. acc 0.443; cmdonly bal. acc 0.393
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.780 | 98.4 | -2.86 | -17.6 | 29.3 | 0.67 | 43.6 | 14.3 | 7.0 | 14.3 | 1.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.770 | 24.4 | -2.51 | -12.5 | 25.6 | 0.66 | 38.6 | 13.0 | 8.9 | 13.6 | 1.99 | 0.0 |
| learned mitigator (this phase) | 0.859 | 25.7 | -1.89 | -10.5 | 25.1 | 0.39 | 59.5 | 34.3 | 5.6 | 8.6 | 1.75 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S022.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.781 | 130.4 | -2.94 | -18.1 | 29.3 | 0.67 | 43.6 | 14.3 | 7.0 | 14.3 | 1.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.770 | 32.4 | -2.51 | -12.6 | 25.8 | 0.66 | 38.9 | 13.1 | 8.9 | 13.6 | 1.97 | – |
| learned mitigator (this phase) | 0.859 | 34.1 | -1.89 | -10.8 | 25.1 | 0.39 | 59.5 | 34.4 | 5.6 | 8.6 | 1.75 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.780 | 105.8 | -2.86 | -17.7 | 29.3 | 0.67 | 43.6 | 14.3 | 7.0 | 14.3 | 1.75 | – |
| Butterworth command reducer only | 0.766 | 2.3 | -2.30 | -11.5 | 25.9 | 0.67 | 38.5 | 12.6 | 9.3 | 12.2 | 1.99 | – |
| learned: command history only | 0.756 | 0.2 | -1.69 | -8.1 | 10.6 | 0.49 | 16.0 | 5.4 | 4.7 | 4.3 | 3.04 | – |
| learned: decoder probs only | 0.885 | 0.3 | -1.91 | -7.8 | 29.0 | 0.39 | 65.6 | 36.5 | 6.5 | 8.3 | 2.24 | – |
| learned: probs + command (deployed) | 0.895 | 0.4 | -1.94 | -8.2 | 31.3 | 0.42 | 68.6 | 37.3 | 6.1 | 8.8 | 1.46 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S022.png)
