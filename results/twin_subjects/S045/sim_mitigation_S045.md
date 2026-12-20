# Sim-in-the-loop jitter mitigation - S045

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.418; probsonly bal. acc 0.435; cmdonly bal. acc 0.361
- output: hard, threshold 0.4, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.801 | 101.5 | -2.52 | -17.7 | 19.4 | 0.39 | 43.0 | 23.6 | 2.9 | 13.1 | 1.74 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.773 | 21.5 | -2.13 | -13.7 | 17.0 | 0.40 | 34.7 | 17.7 | 4.9 | 9.5 | 1.98 | 0.0 |
| learned mitigator (this phase) | 0.829 | 23.1 | -2.02 | -12.3 | 25.9 | 0.40 | 48.1 | 22.2 | 8.3 | 9.0 | 1.96 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S045.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.802 | 134.7 | -2.57 | -18.0 | 19.4 | 0.39 | 43.0 | 23.6 | 2.9 | 13.1 | 1.74 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.773 | 28.4 | -2.13 | -13.9 | 17.2 | 0.40 | 35.1 | 17.9 | 4.4 | 9.5 | 1.96 | – |
| learned mitigator (this phase) | 0.829 | 30.6 | -2.02 | -12.6 | 25.9 | 0.40 | 48.1 | 22.2 | 8.3 | 9.0 | 1.96 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.801 | 109.3 | -2.52 | -17.7 | 19.4 | 0.39 | 43.0 | 23.6 | 2.9 | 13.1 | 1.74 | – |
| Butterworth command reducer only | 0.779 | 2.5 | -2.09 | -12.4 | 16.9 | 0.40 | 35.4 | 18.6 | 5.4 | 10.2 | 1.98 | – |
| learned: command history only | 0.824 | 0.7 | -1.91 | -9.3 | 13.3 | 0.39 | 30.5 | 17.2 | 6.3 | 7.3 | 2.40 | – |
| learned: decoder probs only | 0.939 | 0.8 | -2.24 | -9.5 | 33.5 | 0.38 | 86.8 | 53.3 | 11.2 | 9.5 | 0.42 | – |
| learned: probs + command (deployed) | 0.882 | 0.7 | -2.01 | -8.9 | 28.9 | 0.39 | 55.2 | 26.3 | 8.3 | 8.0 | 1.70 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S045.png)
