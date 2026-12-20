# Sim-in-the-loop jitter mitigation - S081

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.299; probsonly bal. acc 0.276; cmdonly bal. acc 0.231
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.073 | 176.7 | -2.67 | -17.2 | 34.8 | 0.39 | 89.3 | 54.5 | 8.3 | 51.6 | 0.38 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.976 | 23.9 | -2.43 | -10.1 | 20.6 | 0.36 | 56.9 | 36.3 | 5.4 | 7.8 | 1.83 | 0.0 |
| learned mitigator (this phase) | 0.859 | 21.4 | -2.13 | -10.0 | 18.2 | 0.37 | 47.4 | 29.2 | 13.7 | 11.9 | 0.44 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S081.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.077 | 234.1 | -2.67 | -18.2 | 34.8 | 0.39 | 89.3 | 54.5 | 8.3 | 51.6 | 0.38 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.976 | 31.7 | -2.43 | -10.3 | 20.6 | 0.36 | 56.9 | 36.3 | 5.4 | 7.8 | 1.83 | – |
| learned mitigator (this phase) | 0.859 | 28.4 | -2.13 | -10.1 | 18.2 | 0.37 | 47.5 | 29.3 | 13.7 | 11.9 | 0.44 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.074 | 190.0 | -2.67 | -16.9 | 34.8 | 0.39 | 89.3 | 54.5 | 8.3 | 51.6 | 0.38 | – |
| Butterworth command reducer only | 0.996 | 1.2 | -2.41 | -10.8 | 32.4 | 0.40 | 80.4 | 48.0 | 16.6 | 27.4 | 0.83 | – |
| learned: command history only | 0.839 | 0.4 | -2.08 | -8.8 | 14.5 | 0.32 | 43.3 | 28.8 | 13.2 | 9.0 | 0.69 | – |
| learned: decoder probs only | 0.952 | 0.4 | -2.45 | -7.0 | 19.5 | 0.31 | 62.0 | 42.5 | 10.7 | 9.5 | 0.64 | – |
| learned: probs + command (deployed) | 0.956 | 0.5 | -2.12 | -7.1 | 26.0 | 0.34 | 76.5 | 50.5 | 13.7 | 12.8 | 0.23 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S081.png)
