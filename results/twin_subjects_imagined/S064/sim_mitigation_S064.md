# Sim-in-the-loop jitter mitigation - S064

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.377; probsonly bal. acc 0.398; cmdonly bal. acc 0.313
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.011 | 143.6 | -2.93 | -17.6 | 18.4 | 0.27 | 53.7 | 35.3 | 9.8 | 29.3 | 1.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.949 | 27.1 | -2.14 | -12.7 | 13.6 | 0.22 | 35.3 | 21.7 | 8.3 | 6.8 | 0.34 | 0.0 |
| learned mitigator (this phase) | 0.902 | 29.7 | -2.20 | -14.4 | 13.0 | 0.29 | 38.8 | 25.8 | 11.7 | 9.0 | 0.00 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S064.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.014 | 190.4 | -2.94 | -18.0 | 18.4 | 0.27 | 53.7 | 35.3 | 9.8 | 29.3 | 1.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.949 | 35.9 | -2.15 | -12.9 | 13.6 | 0.22 | 35.4 | 21.8 | 8.3 | 6.8 | 0.33 | – |
| learned mitigator (this phase) | 0.902 | 39.4 | -2.43 | -14.2 | 13.0 | 0.29 | 38.8 | 25.9 | 11.7 | 9.0 | 0.00 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.012 | 154.5 | -2.93 | -17.5 | 18.4 | 0.27 | 53.6 | 35.3 | 9.8 | 29.3 | 1.75 | – |
| Butterworth command reducer only | 0.953 | 2.0 | -2.50 | -12.1 | 14.7 | 0.27 | 43.6 | 28.8 | 18.0 | 16.5 | 0.83 | – |
| learned: command history only | 0.760 | 0.2 | -1.98 | -8.0 | 3.7 | 0.24 | 8.1 | 4.4 | 3.4 | 2.7 | 0.40 | – |
| learned: decoder probs only | 1.122 | 0.4 | -2.30 | 0.4 | 23.3 | 0.27 | 87.2 | 63.9 | 6.8 | 6.5 | 0.00 | – |
| learned: probs + command (deployed) | 1.069 | 0.5 | -2.36 | -5.7 | 27.0 | 0.30 | 86.5 | 59.5 | 14.1 | 9.5 | 0.00 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S064.png)
