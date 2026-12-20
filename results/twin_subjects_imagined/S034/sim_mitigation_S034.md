# Sim-in-the-loop jitter mitigation - S034

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.466; probsonly bal. acc 0.454; cmdonly bal. acc 0.395
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.896 | 107.1 | -2.63 | -16.8 | 33.3 | 0.50 | 65.2 | 31.8 | 10.7 | 21.3 | 1.44 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.866 | 31.4 | -2.50 | -13.2 | 29.6 | 0.48 | 58.0 | 28.4 | 12.2 | 13.8 | 0.73 | 0.0 |
| learned mitigator (this phase) | 0.796 | 19.5 | -2.52 | -8.9 | 35.3 | 0.72 | 49.3 | 13.9 | 6.8 | 7.5 | 1.75 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S034.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.898 | 142.0 | -2.81 | -17.7 | 33.3 | 0.50 | 65.2 | 31.8 | 10.7 | 21.3 | 1.44 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.867 | 41.5 | -2.50 | -13.4 | 29.7 | 0.48 | 58.2 | 28.5 | 13.2 | 13.8 | 0.73 | – |
| learned mitigator (this phase) | 0.796 | 25.8 | -2.52 | -9.0 | 35.4 | 0.72 | 49.3 | 14.0 | 6.8 | 7.5 | 1.74 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.896 | 115.2 | -2.62 | -16.7 | 33.3 | 0.50 | 65.1 | 31.8 | 10.7 | 21.3 | 1.44 | – |
| Butterworth command reducer only | 0.872 | 2.5 | -2.30 | -10.9 | 32.2 | 0.49 | 63.6 | 31.4 | 14.1 | 19.6 | 1.42 | – |
| learned: command history only | 0.777 | 0.3 | -1.88 | -7.7 | 18.5 | 0.47 | 34.1 | 15.7 | 6.8 | 6.5 | 1.81 | – |
| learned: decoder probs only | 0.848 | 0.3 | -2.12 | -7.5 | 37.1 | 0.69 | 52.5 | 15.5 | 7.8 | 6.5 | 1.66 | – |
| learned: probs + command (deployed) | 0.860 | 0.4 | -2.27 | -7.7 | 37.5 | 0.64 | 57.2 | 19.7 | 8.8 | 9.5 | 1.63 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S034.png)
