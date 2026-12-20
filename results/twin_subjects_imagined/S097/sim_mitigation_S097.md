# Sim-in-the-loop jitter mitigation - S097

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.211; probsonly bal. acc 0.207; cmdonly bal. acc 0.218
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.994 | 141.3 | -3.87 | -17.7 | 17.4 | 0.27 | 56.6 | 39.3 | 20.0 | 32.2 | 2.31 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.872 | 20.9 | -1.85 | -9.9 | 11.8 | 0.26 | 40.0 | 28.2 | 3.4 | 4.4 | 0.42 | 0.0 |
| learned mitigator (this phase) | 0.830 | 13.4 | -1.91 | -12.7 | 1.3 | 0.07 | 15.0 | 13.6 | 13.2 | 8.5 | 2.82 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S097.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.997 | 187.6 | -3.89 | -18.3 | 17.4 | 0.27 | 56.6 | 39.3 | 20.0 | 32.2 | 2.31 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.872 | 27.8 | -1.85 | -10.0 | 11.8 | 0.26 | 40.0 | 28.2 | 3.4 | 4.4 | 0.42 | – |
| learned mitigator (this phase) | 0.830 | 17.1 | -1.91 | -12.8 | 1.3 | 0.07 | 15.0 | 13.6 | 13.2 | 8.5 | 2.82 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.994 | 152.1 | -3.87 | -17.7 | 17.3 | 0.27 | 56.6 | 39.3 | 20.0 | 32.2 | 2.31 | – |
| Butterworth command reducer only | 0.951 | 0.9 | -2.60 | -9.7 | 14.8 | 0.23 | 53.4 | 38.7 | 15.6 | 15.0 | 1.96 | – |
| learned: command history only | 1.174 | 9.0 | -2.66 | -10.7 | 25.0 | 0.29 | 86.4 | 61.3 | 27.3 | 33.7 | 0.92 | – |
| learned: decoder probs only | 1.187 | 8.6 | -2.60 | -13.4 | 20.6 | 0.24 | 87.1 | 66.4 | 21.5 | 29.3 | 1.18 | – |
| learned: probs + command (deployed) | 0.841 | 5.5 | -2.10 | -12.5 | 4.9 | 0.21 | 19.3 | 14.4 | 14.1 | 8.0 | 2.88 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S097.png)
