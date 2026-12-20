# Sim-in-the-loop jitter mitigation - S094

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.369; probsonly bal. acc 0.392; cmdonly bal. acc 0.329
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.904 | 123.0 | -2.85 | -16.9 | 39.8 | 0.56 | 75.6 | 35.7 | 11.2 | 27.9 | 1.25 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.877 | 24.4 | -2.21 | -10.6 | 34.3 | 0.53 | 69.1 | 34.8 | 10.7 | 16.5 | 1.72 | 0.0 |
| learned mitigator (this phase) | 0.821 | 25.2 | -2.07 | -10.8 | 33.8 | 0.57 | 60.1 | 26.3 | 9.3 | 12.1 | 0.79 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S094.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.906 | 163.0 | -2.84 | -17.7 | 39.8 | 0.56 | 75.6 | 35.7 | 11.2 | 27.9 | 1.25 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.877 | 32.4 | -2.21 | -10.8 | 34.2 | 0.53 | 69.0 | 34.8 | 10.7 | 16.5 | 1.71 | – |
| learned mitigator (this phase) | 0.821 | 33.4 | -2.08 | -10.9 | 33.8 | 0.57 | 60.1 | 26.3 | 9.8 | 12.1 | 0.79 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.904 | 132.3 | -2.85 | -16.8 | 39.8 | 0.56 | 75.6 | 35.7 | 11.2 | 27.9 | 1.25 | – |
| Butterworth command reducer only | 0.858 | 1.0 | -2.16 | -9.2 | 33.9 | 0.53 | 68.1 | 34.2 | 13.2 | 19.1 | 1.82 | – |
| learned: command history only | 0.807 | 0.4 | -2.27 | -8.2 | 26.7 | 0.56 | 49.5 | 22.9 | 10.7 | 12.8 | 1.81 | – |
| learned: decoder probs only | 0.846 | 0.4 | -2.15 | -7.6 | 46.4 | 0.65 | 71.3 | 24.9 | 7.3 | 11.4 | 1.29 | – |
| learned: probs + command (deployed) | 0.842 | 0.4 | -2.18 | -7.7 | 44.1 | 0.62 | 72.0 | 27.9 | 9.3 | 13.6 | 1.27 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S094.png)
