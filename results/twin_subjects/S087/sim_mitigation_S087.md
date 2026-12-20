# Sim-in-the-loop jitter mitigation - S087

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.159; probsonly bal. acc 0.162; cmdonly bal. acc 0.231
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.079 | 140.6 | -2.69 | -17.3 | 9.5 | 0.12 | 78.9 | 69.4 | 9.3 | 32.2 | 2.38 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 1.031 | 21.8 | -2.56 | -12.9 | 6.2 | 0.10 | 64.1 | 57.9 | 10.7 | 16.7 | 2.90 | 0.0 |
| learned mitigator (this phase) | 0.787 | 15.2 | -3.02 | -13.4 | 10.1 | 0.34 | 29.5 | 19.3 | 5.4 | 9.0 | 1.31 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S087.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.081 | 186.3 | -2.68 | -17.8 | 9.5 | 0.12 | 78.9 | 69.4 | 9.3 | 32.2 | 2.38 | – |
| Butterworth reducer + decision filter (Phase 5) | 1.031 | 28.8 | -2.56 | -12.9 | 6.2 | 0.10 | 64.3 | 58.1 | 10.7 | 16.7 | 2.89 | – |
| learned mitigator (this phase) | 0.787 | 19.6 | -3.02 | -13.5 | 10.1 | 0.34 | 29.5 | 19.4 | 5.4 | 9.0 | 1.31 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.079 | 151.2 | -2.69 | -17.1 | 9.5 | 0.12 | 78.9 | 69.4 | 9.3 | 32.2 | 2.38 | – |
| Butterworth command reducer only | 1.022 | 2.0 | -2.39 | -12.0 | 8.3 | 0.12 | 67.0 | 58.7 | 11.2 | 24.0 | 2.33 | – |
| learned: command history only | 1.033 | 8.6 | -2.53 | -13.5 | 19.3 | 0.25 | 76.1 | 56.9 | 12.7 | 32.5 | 1.82 | – |
| learned: decoder probs only | 0.855 | 4.6 | -2.01 | -12.3 | 15.0 | 0.28 | 38.7 | 23.6 | 6.3 | 6.1 | 1.45 | – |
| learned: probs + command (deployed) | 0.864 | 5.8 | -2.46 | -12.8 | 15.0 | 0.33 | 44.0 | 29.0 | 6.8 | 11.2 | 1.24 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S087.png)
