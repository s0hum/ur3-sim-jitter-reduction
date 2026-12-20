# Sim-in-the-loop jitter mitigation - S058

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.363; probsonly bal. acc 0.401; cmdonly bal. acc 0.362
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.933 | 123.5 | -2.63 | -17.6 | 17.8 | 0.32 | 55.4 | 37.6 | 11.7 | 20.1 | 0.76 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.888 | 33.4 | -2.33 | -14.2 | 16.6 | 0.33 | 44.7 | 28.1 | 11.2 | 13.3 | 1.09 | 0.0 |
| learned mitigator (this phase) | 0.781 | 15.8 | -1.99 | -10.5 | 0.0 | 0.00 | 16.1 | 16.1 | 3.4 | 3.6 | – | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S058.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.936 | 163.7 | -2.65 | -17.8 | 17.8 | 0.32 | 55.4 | 37.6 | 11.7 | 20.1 | 0.76 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.888 | 44.3 | -2.35 | -14.4 | 16.8 | 0.33 | 45.0 | 28.2 | 11.2 | 13.3 | 1.07 | – |
| learned mitigator (this phase) | 0.781 | 20.9 | -1.99 | -10.6 | 0.0 | 0.00 | 16.1 | 16.1 | 3.4 | 3.6 | – | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.934 | 132.9 | -2.63 | -17.5 | 17.8 | 0.32 | 55.4 | 37.6 | 11.7 | 20.1 | 0.76 | – |
| Butterworth command reducer only | 0.879 | 1.7 | -2.19 | -11.9 | 16.1 | 0.34 | 44.9 | 28.8 | 14.1 | 14.8 | 0.96 | – |
| learned: command history only | 0.802 | 0.4 | -1.95 | -9.8 | 5.9 | 0.29 | 26.1 | 20.1 | 6.8 | 5.1 | 2.11 | – |
| learned: decoder probs only | 1.117 | 0.3 | -2.19 | 2.2 | 19.7 | 0.20 | 72.1 | 52.4 | 5.4 | 4.4 | 0.00 | – |
| learned: probs + command (deployed) | 1.026 | 0.3 | -1.94 | -2.0 | 19.0 | 0.21 | 63.0 | 44.0 | 4.4 | 3.2 | 0.00 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S058.png)
