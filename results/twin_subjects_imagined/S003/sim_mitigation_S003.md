# Sim-in-the-loop jitter mitigation - S003

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.322; probsonly bal. acc 0.327; cmdonly bal. acc 0.306
- output: hard, threshold 0.3, low-pass 1.00 Hz (0.5 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.096 | 167.9 | -2.86 | -17.6 | 24.1 | 0.28 | 78.7 | 54.6 | 8.9 | 37.9 | 0.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.984 | 31.8 | -2.38 | -13.7 | 20.9 | 0.32 | 62.7 | 41.8 | 9.3 | 9.8 | 0.00 | 0.0 |
| learned mitigator (this phase) | 0.868 | 25.7 | -2.47 | -14.0 | 9.2 | 0.26 | 35.5 | 26.3 | 14.9 | 11.0 | 0.12 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S003.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.100 | 222.6 | -2.84 | -18.0 | 24.1 | 0.28 | 78.7 | 54.6 | 8.9 | 37.9 | 0.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.984 | 42.1 | -2.38 | -13.9 | 20.9 | 0.32 | 62.8 | 41.9 | 9.3 | 9.8 | 0.00 | – |
| learned mitigator (this phase) | 0.868 | 34.0 | -2.47 | -14.2 | 9.2 | 0.26 | 35.4 | 26.2 | 14.9 | 11.0 | 0.10 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.097 | 180.7 | -2.85 | -17.4 | 24.1 | 0.28 | 78.7 | 54.6 | 8.9 | 37.9 | 0.00 | – |
| Butterworth command reducer only | 1.054 | 3.0 | -2.67 | -12.6 | 23.6 | 0.29 | 74.7 | 51.1 | 21.9 | 21.9 | 0.00 | – |
| learned: command history only | 1.083 | 4.8 | -2.78 | -14.2 | 18.5 | 0.24 | 75.3 | 56.8 | 43.9 | 31.5 | 0.06 | – |
| learned: decoder probs only | 0.919 | 2.4 | -2.52 | -12.1 | 9.2 | 0.23 | 44.0 | 34.8 | 16.8 | 8.8 | 1.00 | – |
| learned: probs + command (deployed) | 0.914 | 3.0 | -2.44 | -12.1 | 10.4 | 0.26 | 45.4 | 35.0 | 19.1 | 12.6 | 1.04 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S003.png)
