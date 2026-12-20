# Sim-in-the-loop jitter mitigation - S001


Source: **gazebo**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 0.94. 

## Learned mitigator

- trained on 5 logged gazebo sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 0.994)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.405; probsonly bal. acc 0.396; cmdonly bal. acc 0.305
- output: hard, threshold 0.5, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.849 | 135.9 | -3.23 | -11.5 | 16.7 | 24.6 | 12.1 | 16.7 | 2.26 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.805 | 26.4 | -2.59 | -10.8 | 13.7 | 19.5 | 7.9 | 8.6 | 2.71 | 0.0 |
| learned mitigator (this phase) | 0.762 | 24.9 | -2.06 | -9.0 | 17.4 | 17.6 | 9.4 | 8.6 | 1.49 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S001.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.849 | 136.4 | -3.24 | -17.9 | 16.7 | 24.6 | 12.1 | 16.7 | 2.26 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.805 | 28.1 | -2.56 | -12.7 | 13.7 | 19.5 | 7.9 | 8.6 | 2.70 | – |
| learned mitigator (this phase) | 0.762 | 25.6 | -2.01 | -12.0 | 17.4 | 17.6 | 9.4 | 8.6 | 1.49 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 0 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.848 | 136.4 | -2.92 | -17.8 | 16.8 | 24.5 | 12.1 | 16.7 | 2.25 | – |
| Butterworth command reducer only | 0.817 | 1.4 | -2.26 | -10.0 | 14.5 | 22.6 | 10.7 | 10.7 | 2.58 | – |
| learned: command history only | 0.720 | 0.4 | -1.89 | -9.1 | 3.7 | 5.5 | 3.7 | 1.4 | 2.33 | – |
| learned: decoder probs only | 0.775 | 0.6 | -2.13 | -8.9 | 21.0 | 18.1 | 9.3 | 5.7 | 1.79 | – |
| learned: probs + command (deployed) | 0.784 | 0.7 | -2.11 | -9.2 | 20.1 | 21.4 | 10.3 | 8.6 | 1.73 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S001.png)
