# Sim-in-the-loop jitter mitigation - S025

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.433; probsonly bal. acc 0.412; cmdonly bal. acc 0.381
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.945 | 118.8 | -2.89 | -17.4 | 19.5 | 0.38 | 59.1 | 39.6 | 10.2 | 20.1 | 2.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.867 | 32.3 | -2.26 | -13.8 | 18.3 | 0.40 | 46.1 | 27.8 | 13.7 | 13.3 | 0.47 | 0.0 |
| learned mitigator (this phase) | 0.874 | 31.4 | -2.29 | -12.7 | 16.6 | 0.44 | 46.1 | 29.6 | 11.2 | 10.7 | 0.48 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S025.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.947 | 157.4 | -3.04 | -17.8 | 19.5 | 0.38 | 59.1 | 39.6 | 10.2 | 20.1 | 2.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.868 | 42.8 | -2.26 | -14.0 | 18.4 | 0.40 | 46.4 | 27.9 | 13.7 | 13.3 | 0.45 | – |
| learned mitigator (this phase) | 0.874 | 41.6 | -2.30 | -13.1 | 16.6 | 0.44 | 46.2 | 29.6 | 11.2 | 10.7 | 0.48 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.945 | 127.8 | -2.90 | -17.4 | 19.5 | 0.38 | 59.1 | 39.6 | 10.2 | 20.1 | 2.00 | – |
| Butterworth command reducer only | 0.888 | 1.7 | -2.34 | -11.3 | 18.7 | 0.40 | 51.6 | 32.9 | 14.1 | 14.3 | 0.28 | – |
| learned: command history only | 0.839 | 0.4 | -2.07 | -9.2 | 24.2 | 0.46 | 53.1 | 28.9 | 10.7 | 10.9 | 0.50 | – |
| learned: decoder probs only | 0.930 | 0.5 | -2.13 | -8.5 | 27.5 | 0.43 | 67.2 | 39.7 | 9.3 | 10.4 | 0.24 | – |
| learned: probs + command (deployed) | 0.928 | 0.5 | -2.26 | -8.9 | 29.2 | 0.43 | 68.7 | 39.5 | 11.2 | 10.9 | 0.24 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S025.png)
