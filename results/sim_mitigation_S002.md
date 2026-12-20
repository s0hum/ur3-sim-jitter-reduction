# Sim-in-the-loop jitter mitigation - S002


Source: **gazebo**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 0.94. 

## Learned mitigator

- trained on 5 logged gazebo sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 20 ms (R² 0.987)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.529; probsonly bal. acc 0.533; cmdonly bal. acc 0.374
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.867 | 143.1 | -2.87 | -13.9 | 20.4 | 0.43 | 47.5 | 27.1 | 8.3 | 19.2 | 2.02 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.843 | 29.2 | -2.23 | -11.6 | 16.1 | 0.43 | 38.6 | 22.5 | 7.3 | 12.9 | 2.31 | 0.0 |
| learned mitigator (this phase) | 0.665 | 19.6 | -2.05 | -10.9 | 28.4 | 0.68 | 35.0 | 6.6 | 4.4 | 5.3 | 2.26 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S002.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.867 | 143.5 | -2.87 | -17.9 | 20.4 | 0.43 | 47.5 | 27.1 | 8.3 | 19.2 | 2.02 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.843 | 29.9 | -2.21 | -12.1 | 16.1 | 0.43 | 38.6 | 22.5 | 7.3 | 12.9 | 2.31 | – |
| learned mitigator (this phase) | 0.664 | 20.0 | -2.05 | -12.2 | 28.5 | 0.68 | 35.1 | 6.6 | 4.4 | 5.3 | 2.24 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 0 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.867 | 143.5 | -2.87 | -17.9 | 20.5 | 0.43 | 47.6 | 27.1 | 8.3 | 19.2 | 2.00 | – |
| Butterworth command reducer only | 0.832 | 1.5 | -2.09 | -10.3 | 17.6 | 0.45 | 40.3 | 22.7 | 9.3 | 13.8 | 2.20 | – |
| learned: command history only | 0.715 | 0.1 | -1.92 | -6.9 | 5.0 | 0.47 | 9.5 | 4.5 | 2.0 | 1.9 | 2.68 | – |
| learned: decoder probs only | 0.674 | 0.2 | -1.88 | -6.0 | 31.4 | 0.56 | 42.9 | 11.5 | 4.4 | 5.1 | 2.37 | – |
| learned: probs + command (deployed) | 0.678 | 0.2 | -1.95 | -6.4 | 33.9 | 0.67 | 44.1 | 10.2 | 3.9 | 6.1 | 2.06 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S002.png)
