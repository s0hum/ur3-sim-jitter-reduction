# Sim-in-the-loop jitter mitigation - S064

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.405; probsonly bal. acc 0.424; cmdonly bal. acc 0.330
- output: hard, threshold 0.5, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.920 | 124.8 | -2.56 | -17.3 | 34.8 | 0.50 | 69.0 | 34.3 | 12.7 | 25.2 | 1.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.858 | 25.9 | -2.39 | -11.8 | 29.1 | 0.53 | 51.1 | 21.9 | 13.7 | 13.3 | 1.59 | 0.0 |
| learned mitigator (this phase) | 0.736 | 16.9 | -1.99 | -10.6 | 22.8 | 0.68 | 33.0 | 10.2 | 5.4 | 5.8 | 0.58 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S064.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.922 | 165.5 | -2.61 | -17.9 | 34.8 | 0.50 | 69.0 | 34.3 | 12.7 | 25.2 | 1.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.858 | 34.3 | -2.39 | -11.9 | 29.2 | 0.53 | 51.3 | 22.1 | 12.2 | 13.3 | 1.57 | – |
| learned mitigator (this phase) | 0.736 | 22.4 | -2.00 | -10.8 | 22.8 | 0.68 | 33.0 | 10.2 | 5.4 | 5.8 | 0.58 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.920 | 134.3 | -2.55 | -17.3 | 34.8 | 0.50 | 69.0 | 34.3 | 12.7 | 25.2 | 1.00 | – |
| Butterworth command reducer only | 0.869 | 1.7 | -2.20 | -10.6 | 32.7 | 0.51 | 62.5 | 29.7 | 13.7 | 17.9 | 1.20 | – |
| learned: command history only | 0.754 | 0.6 | -1.81 | -9.3 | 19.2 | 0.52 | 30.7 | 11.5 | 4.4 | 6.3 | 2.38 | – |
| learned: decoder probs only | 0.744 | 0.5 | -1.87 | -8.1 | 28.9 | 0.72 | 38.9 | 10.1 | 5.9 | 4.1 | 0.48 | – |
| learned: probs + command (deployed) | 0.765 | 0.7 | -2.15 | -8.9 | 27.3 | 0.55 | 44.2 | 16.8 | 6.8 | 6.5 | 0.42 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S064.png)
