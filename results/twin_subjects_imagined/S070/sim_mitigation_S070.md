# Sim-in-the-loop jitter mitigation - S070

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.234; probsonly bal. acc 0.261; cmdonly bal. acc 0.287
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.862 | 116.2 | -3.29 | -17.5 | 38.1 | 0.58 | 66.2 | 28.1 | 12.7 | 25.2 | 1.31 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.839 | 23.2 | -2.41 | -11.5 | 31.1 | 0.56 | 55.6 | 24.4 | 8.8 | 14.3 | 1.98 | 0.0 |
| learned mitigator (this phase) | 0.888 | 27.2 | -2.76 | -14.0 | 35.7 | 0.48 | 74.4 | 38.7 | 18.0 | 25.5 | 1.00 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S070.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.864 | 154.0 | -3.32 | -18.2 | 38.1 | 0.58 | 66.2 | 28.1 | 12.7 | 25.2 | 1.31 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.838 | 30.8 | -2.41 | -11.6 | 31.4 | 0.56 | 56.0 | 24.6 | 8.3 | 14.3 | 1.96 | – |
| learned mitigator (this phase) | 0.888 | 35.4 | -2.76 | -14.2 | 35.7 | 0.48 | 74.4 | 38.7 | 18.0 | 25.5 | 1.00 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.863 | 125.0 | -3.29 | -17.6 | 38.1 | 0.58 | 66.2 | 28.2 | 12.7 | 25.2 | 1.31 | – |
| Butterworth command reducer only | 0.832 | 1.6 | -2.36 | -9.9 | 35.7 | 0.57 | 63.2 | 27.4 | 9.8 | 19.1 | 1.62 | – |
| learned: command history only | 0.923 | 8.5 | -2.48 | -13.1 | 39.5 | 0.48 | 80.2 | 40.6 | 16.6 | 32.7 | 1.39 | – |
| learned: decoder probs only | 0.961 | 7.9 | -2.50 | -11.7 | 41.7 | 0.45 | 93.1 | 51.5 | 17.1 | 28.1 | 0.78 | – |
| learned: probs + command (deployed) | 0.937 | 8.4 | -2.53 | -11.7 | 41.2 | 0.45 | 90.9 | 49.7 | 18.0 | 28.4 | 1.12 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S070.png)
