# Sim-in-the-loop jitter mitigation - S001


Source: **gazebo**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 0.98. 

## Learned mitigator

- trained on 5 logged gazebo sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 20 ms (R² 0.989)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.403; probsonly bal. acc 0.393; cmdonly bal. acc 0.300
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.847 | 134.9 | -2.76 | -11.5 | 16.6 | 0.41 | 40.8 | 24.3 | 12.1 | 16.2 | 2.39 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.806 | 25.8 | -2.73 | -10.9 | 15.2 | 0.42 | 35.9 | 20.6 | 8.9 | 9.5 | 2.65 | 0.0 |
| learned mitigator (this phase) | 0.777 | 18.7 | -2.06 | -9.9 | 24.5 | 0.54 | 52.7 | 28.1 | 8.4 | 10.3 | 1.39 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S001.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.847 | 135.1 | -2.83 | -17.8 | 16.7 | 0.41 | 40.9 | 24.3 | 12.1 | 16.2 | 2.38 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.806 | 27.7 | -2.71 | -11.5 | 15.2 | 0.42 | 35.9 | 20.6 | 8.9 | 9.5 | 2.65 | – |
| learned mitigator (this phase) | 0.777 | 20.0 | -2.06 | -9.7 | 24.5 | 0.54 | 52.7 | 28.1 | 8.4 | 10.3 | 1.39 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 20 ms, R² 0.988).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.843 | 73.0 | -2.50 | -16.8 | 16.6 | 0.41 | 40.7 | 24.1 | 16.8 | 16.2 | 2.37 | – |
| Butterworth command reducer only | 0.816 | 1.4 | -2.25 | -9.9 | 14.3 | 0.39 | 36.7 | 22.4 | 10.7 | 10.7 | 2.59 | – |
| learned: command history only | 0.759 | 0.2 | -2.07 | -7.4 | 5.8 | 0.54 | 15.4 | 9.6 | 5.1 | 3.3 | 2.90 | – |
| learned: decoder probs only | 0.811 | 0.3 | -2.26 | -8.3 | 27.5 | 0.46 | 54.6 | 27.1 | 9.8 | 8.1 | 0.78 | – |
| learned: probs + command (deployed) | 0.817 | 0.3 | -2.14 | -8.3 | 27.1 | 0.48 | 58.8 | 31.7 | 9.8 | 11.0 | 1.36 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S001.png)
