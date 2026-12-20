# Sim-in-the-loop jitter mitigation - S021

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.264; probsonly bal. acc 0.299; cmdonly bal. acc 0.232
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.012 | 134.0 | -2.83 | -17.1 | 20.4 | 0.27 | 78.0 | 57.6 | 11.7 | 28.6 | 1.50 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.942 | 21.7 | -2.39 | -12.5 | 14.8 | 0.26 | 62.4 | 47.5 | 15.4 | 16.9 | 1.73 | 0.0 |
| learned mitigator (this phase) | 0.845 | 25.1 | -2.25 | -11.1 | 18.7 | 0.30 | 58.5 | 39.8 | 9.3 | 11.0 | 1.52 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S021.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.015 | 177.7 | -2.92 | -17.8 | 20.4 | 0.27 | 78.0 | 57.6 | 11.7 | 28.6 | 1.50 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.942 | 28.8 | -2.40 | -12.5 | 14.9 | 0.26 | 62.6 | 47.6 | 14.0 | 16.9 | 1.72 | – |
| learned mitigator (this phase) | 0.845 | 33.2 | -2.25 | -11.3 | 18.7 | 0.30 | 58.6 | 39.9 | 9.3 | 11.0 | 1.51 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.013 | 144.1 | -2.83 | -16.9 | 20.4 | 0.27 | 78.0 | 57.6 | 11.7 | 28.6 | 1.50 | – |
| Butterworth command reducer only | 0.956 | 1.9 | -2.37 | -11.4 | 19.3 | 0.29 | 69.8 | 50.5 | 14.5 | 20.0 | 1.69 | – |
| learned: command history only | 0.899 | 0.4 | -2.10 | -8.6 | 13.1 | 0.31 | 53.0 | 39.9 | 12.6 | 12.6 | 0.98 | – |
| learned: decoder probs only | 0.919 | 0.4 | -2.10 | -7.9 | 22.7 | 0.30 | 80.0 | 57.3 | 13.5 | 11.2 | 1.28 | – |
| learned: probs + command (deployed) | 0.889 | 0.4 | -2.16 | -8.0 | 21.1 | 0.31 | 74.6 | 53.5 | 9.8 | 11.5 | 1.29 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S021.png)
