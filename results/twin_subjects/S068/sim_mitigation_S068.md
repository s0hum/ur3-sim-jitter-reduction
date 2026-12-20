# Sim-in-the-loop jitter mitigation - S068

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.207; probsonly bal. acc 0.198; cmdonly bal. acc 0.253
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.888 | 105.4 | -2.62 | -17.4 | 24.3 | 0.52 | 47.8 | 23.5 | 4.9 | 15.3 | 1.88 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.865 | 26.0 | -2.30 | -13.2 | 21.1 | 0.52 | 40.4 | 19.3 | 6.3 | 9.5 | 2.39 | 0.0 |
| learned mitigator (this phase) | 0.774 | 15.6 | -2.24 | -13.7 | 18.7 | 0.53 | 33.8 | 15.1 | 3.4 | 9.9 | 1.74 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S068.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.889 | 139.8 | -2.68 | -17.7 | 24.3 | 0.52 | 47.8 | 23.5 | 4.9 | 15.3 | 1.88 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.865 | 34.5 | -2.31 | -13.4 | 21.3 | 0.52 | 40.8 | 19.5 | 6.3 | 9.5 | 2.38 | – |
| learned mitigator (this phase) | 0.774 | 20.0 | -2.24 | -13.8 | 18.8 | 0.53 | 33.9 | 15.1 | 3.4 | 9.9 | 1.74 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.888 | 113.4 | -2.62 | -17.4 | 24.3 | 0.52 | 47.8 | 23.5 | 4.9 | 15.3 | 1.88 | – |
| Butterworth command reducer only | 0.867 | 2.5 | -2.25 | -11.7 | 21.3 | 0.51 | 42.4 | 21.1 | 8.8 | 11.4 | 2.12 | – |
| learned: command history only | 1.031 | 10.1 | -2.60 | -13.4 | 34.8 | 0.41 | 84.5 | 49.7 | 30.2 | 27.9 | 0.95 | – |
| learned: decoder probs only | 0.738 | 4.7 | -2.00 | -12.7 | 21.2 | 0.56 | 34.4 | 13.2 | 0.5 | 7.8 | 1.89 | – |
| learned: probs + command (deployed) | 0.754 | 6.1 | -2.15 | -13.2 | 21.6 | 0.55 | 36.7 | 15.1 | 2.4 | 9.5 | 1.79 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S068.png)
