# Sim-in-the-loop jitter mitigation - S099

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.226; probsonly bal. acc 0.266; cmdonly bal. acc 0.316
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.907 | 115.3 | -2.68 | -17.4 | 16.5 | 0.41 | 38.2 | 21.7 | 17.6 | 18.2 | 0.88 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.855 | 27.0 | -2.24 | -12.4 | 13.4 | 0.43 | 28.9 | 15.5 | 9.3 | 8.0 | 0.62 | 0.0 |
| learned mitigator (this phase) | 1.030 | 33.1 | -2.84 | -14.8 | 24.6 | 0.37 | 62.7 | 38.1 | 28.3 | 24.2 | 0.78 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S099.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.909 | 152.8 | -2.83 | -17.9 | 16.5 | 0.41 | 38.2 | 21.7 | 17.6 | 18.2 | 0.88 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.856 | 35.8 | -2.23 | -12.6 | 13.4 | 0.43 | 29.0 | 15.5 | 9.3 | 8.0 | 0.62 | – |
| learned mitigator (this phase) | 1.030 | 43.0 | -2.92 | -14.9 | 24.6 | 0.37 | 62.8 | 38.1 | 28.3 | 24.2 | 0.78 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.908 | 124.0 | -2.68 | -17.5 | 16.5 | 0.41 | 38.2 | 21.7 | 17.6 | 18.2 | 0.88 | – |
| Butterworth command reducer only | 0.861 | 1.6 | -2.25 | -10.0 | 15.5 | 0.41 | 35.2 | 19.6 | 15.6 | 11.2 | 0.89 | – |
| learned: command history only | 1.003 | 9.6 | -2.83 | -13.2 | 23.0 | 0.38 | 58.6 | 35.6 | 25.9 | 27.4 | 0.57 | – |
| learned: decoder probs only | 1.188 | 9.2 | -2.72 | -10.9 | 30.5 | 0.35 | 86.2 | 55.7 | 23.4 | 23.3 | 0.83 | – |
| learned: probs + command (deployed) | 1.150 | 9.7 | -2.84 | -12.0 | 33.8 | 0.40 | 84.4 | 50.6 | 24.9 | 23.8 | 0.00 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S099.png)
