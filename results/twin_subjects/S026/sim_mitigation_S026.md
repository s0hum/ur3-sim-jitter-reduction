# Sim-in-the-loop jitter mitigation - S026

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.603; probsonly bal. acc 0.631; cmdonly bal. acc 0.514
- output: soft, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.911 | 119.2 | -2.71 | -17.5 | 10.4 | 0.22 | 46.9 | 36.5 | 8.8 | 23.5 | 1.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.860 | 25.9 | -2.14 | -12.1 | 8.6 | 0.21 | 40.1 | 31.5 | 8.8 | 12.1 | 1.46 | 0.0 |
| learned mitigator (this phase) | 0.794 | 15.6 | -2.05 | -10.2 | 0.0 | 0.00 | 29.5 | 29.5 | 7.8 | 6.5 | – | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S026.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.913 | 158.0 | -2.84 | -18.1 | 10.4 | 0.22 | 46.9 | 36.5 | 8.8 | 23.5 | 1.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.860 | 34.3 | -2.15 | -12.3 | 8.7 | 0.21 | 40.4 | 31.7 | 8.8 | 12.1 | 1.46 | – |
| learned mitigator (this phase) | 0.794 | 20.6 | -2.05 | -10.3 | 0.0 | 0.00 | 29.5 | 29.5 | 7.8 | 6.5 | – | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.911 | 128.2 | -2.71 | -17.5 | 10.4 | 0.22 | 46.9 | 36.5 | 8.8 | 23.5 | 1.75 | – |
| Butterworth command reducer only | 0.858 | 1.7 | -2.12 | -10.6 | 9.9 | 0.24 | 41.4 | 31.6 | 10.7 | 15.3 | 1.38 | – |
| learned: command history only | 0.785 | 0.4 | -2.06 | -7.1 | 4.8 | 0.18 | 27.0 | 22.2 | 4.9 | 6.5 | 2.16 | – |
| learned: decoder probs only | 0.834 | 0.3 | -1.92 | -7.7 | 0.0 | 0.00 | 41.5 | 41.5 | 5.4 | 6.8 | – | – |
| learned: probs + command (deployed) | 0.808 | 0.3 | -2.00 | -7.8 | 0.0 | 0.00 | 29.0 | 29.0 | 6.8 | 5.6 | – | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S026.png)
