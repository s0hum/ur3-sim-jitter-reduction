# Sim-in-the-loop jitter mitigation - S006

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.226; probsonly bal. acc 0.226; cmdonly bal. acc 0.290
- output: hard, threshold 0, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.892 | 105.0 | -3.11 | -17.5 | 8.3 | 0.24 | 40.9 | 32.6 | 6.8 | 13.8 | 0.50 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.846 | 21.6 | -2.32 | -12.4 | 7.6 | 0.28 | 33.7 | 26.1 | 7.8 | 8.7 | 0.76 | 0.0 |
| learned mitigator (this phase) | 0.870 | 27.8 | -3.12 | -12.8 | 10.3 | 0.28 | 41.2 | 31.0 | 12.7 | 13.8 | 1.54 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S006.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.894 | 139.4 | -3.34 | -18.2 | 8.3 | 0.24 | 40.9 | 32.6 | 6.8 | 13.8 | 0.50 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.846 | 28.6 | -2.32 | -12.5 | 7.7 | 0.28 | 34.0 | 26.4 | 6.8 | 8.7 | 0.74 | – |
| learned mitigator (this phase) | 0.871 | 36.9 | -3.12 | -13.0 | 10.3 | 0.28 | 41.3 | 31.0 | 12.7 | 13.8 | 1.54 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.892 | 113.0 | -3.12 | -17.5 | 8.3 | 0.24 | 40.9 | 32.7 | 6.8 | 13.8 | 0.50 | – |
| Butterworth command reducer only | 0.846 | 1.4 | -2.24 | -10.5 | 7.2 | 0.27 | 33.2 | 26.0 | 6.3 | 8.0 | 0.66 | – |
| learned: command history only | 1.089 | 1.1 | -2.48 | -6.0 | 16.1 | 0.21 | 78.5 | 62.4 | 15.6 | 13.3 | 0.79 | – |
| learned: decoder probs only | 0.975 | 1.0 | -2.27 | -10.2 | 18.0 | 0.27 | 66.0 | 48.1 | 13.2 | 13.8 | 1.73 | – |
| learned: probs + command (deployed) | 0.966 | 1.0 | -2.30 | -9.9 | 18.0 | 0.27 | 64.9 | 46.9 | 13.7 | 15.3 | 1.56 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S006.png)
