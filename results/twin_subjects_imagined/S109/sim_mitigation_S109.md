# Sim-in-the-loop jitter mitigation - S109

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.208; probsonly bal. acc 0.214; cmdonly bal. acc 0.197
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.105 | 167.1 | -2.97 | -17.7 | 15.6 | 0.22 | 69.3 | 53.7 | 11.2 | 41.9 | 1.24 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.976 | 30.5 | -2.27 | -11.8 | 9.9 | 0.21 | 44.6 | 34.7 | 9.3 | 8.7 | 0.25 | 0.0 |
| learned mitigator (this phase) | 0.731 | 7.1 | -1.62 | -13.0 | 1.2 | 0.25 | 4.4 | 3.1 | 4.9 | 1.9 | 0.62 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S109.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.109 | 221.6 | -2.95 | -18.0 | 15.6 | 0.22 | 69.3 | 53.7 | 11.2 | 41.9 | 1.24 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.977 | 40.4 | -2.28 | -12.1 | 9.9 | 0.21 | 44.6 | 34.7 | 9.3 | 8.7 | 0.24 | – |
| learned mitigator (this phase) | 0.731 | 8.8 | -1.63 | -13.0 | 1.2 | 0.25 | 4.4 | 3.1 | 4.9 | 1.9 | 0.62 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.106 | 179.8 | -2.96 | -17.5 | 15.6 | 0.22 | 69.3 | 53.7 | 11.2 | 41.9 | 1.24 | – |
| Butterworth command reducer only | 1.022 | 0.5 | -2.25 | -9.1 | 7.7 | 0.14 | 52.3 | 44.6 | 14.6 | 11.9 | 0.90 | – |
| learned: command history only | 0.709 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.747 | 2.4 | -1.63 | -12.7 | 1.7 | 0.30 | 5.5 | 3.8 | 2.9 | 1.0 | 0.36 | – |
| learned: probs + command (deployed) | 0.821 | 3.5 | -1.87 | -13.1 | 2.5 | 0.11 | 12.8 | 10.3 | 7.3 | 2.4 | 0.82 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S109.png)
