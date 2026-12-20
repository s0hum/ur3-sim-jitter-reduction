# Sim-in-the-loop jitter mitigation - S002


Source: **gazebo**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 0.98. 

## Learned mitigator

- trained on 5 logged gazebo sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 0.993)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.223; probsonly bal. acc 0.202; cmdonly bal. acc 0.210
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.955 | 142.4 | -2.76 | -15.2 | 20.4 | 0.41 | 55.2 | 34.8 | 11.2 | 16.2 | 1.89 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.933 | 30.0 | -2.24 | -9.8 | 18.2 | 0.41 | 51.1 | 32.9 | 7.3 | 8.5 | 0.96 | 0.0 |
| learned mitigator (this phase) | 0.884 | 28.7 | -2.44 | -9.7 | 17.7 | 0.39 | 50.0 | 32.3 | 12.2 | 11.9 | 0.93 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S002.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.955 | 142.4 | -2.78 | -18.0 | 20.4 | 0.41 | 55.2 | 34.8 | 11.2 | 16.2 | 1.89 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.933 | 30.8 | -2.15 | -11.8 | 18.2 | 0.41 | 51.1 | 32.9 | 7.3 | 8.5 | 0.95 | – |
| learned mitigator (this phase) | 0.884 | 28.8 | -2.36 | -10.8 | 17.7 | 0.39 | 50.0 | 32.3 | 12.2 | 11.9 | 0.93 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 0 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.955 | 142.4 | -2.79 | -18.0 | 20.5 | 0.41 | 55.2 | 34.8 | 11.2 | 16.2 | 1.88 | – |
| Butterworth command reducer only | 0.915 | 1.5 | -2.31 | -10.4 | 19.2 | 0.41 | 52.0 | 32.8 | 13.2 | 12.8 | 2.07 | – |
| learned: command history only | 0.712 | 0.1 | -1.72 | -8.3 | 1.8 | 0.50 | 4.3 | 2.5 | 2.4 | 1.0 | 0.10 | – |
| learned: decoder probs only | 0.714 | 0.1 | -1.68 | -8.6 | 2.7 | 0.38 | 7.0 | 4.3 | 1.0 | 1.2 | 1.44 | – |
| learned: probs + command (deployed) | 1.041 | 0.4 | -2.38 | -6.9 | 24.2 | 0.31 | 75.8 | 51.6 | 13.2 | 13.8 | 0.97 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S002.png)
