# Sim-in-the-loop jitter mitigation - S004

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.557; probsonly bal. acc 0.562; cmdonly bal. acc 0.416
- output: soft, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.741 | 92.6 | -2.65 | -17.4 | 34.7 | 0.72 | 47.6 | 12.9 | 2.9 | 14.1 | 1.31 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.732 | 22.9 | -2.09 | -11.4 | 28.6 | 0.71 | 39.4 | 10.7 | 3.9 | 9.0 | 1.71 | 0.0 |
| learned mitigator (this phase) | 0.757 | 17.5 | -2.03 | -10.0 | 34.4 | 0.66 | 50.4 | 15.9 | 3.9 | 8.2 | 1.52 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S004.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.742 | 122.8 | -2.71 | -17.8 | 34.7 | 0.72 | 47.6 | 12.9 | 2.9 | 14.1 | 1.31 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.732 | 30.3 | -2.10 | -11.6 | 28.8 | 0.71 | 39.7 | 10.8 | 3.9 | 9.0 | 1.70 | – |
| learned mitigator (this phase) | 0.757 | 23.2 | -2.03 | -10.1 | 34.4 | 0.66 | 50.3 | 15.9 | 3.9 | 8.2 | 1.52 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.741 | 99.7 | -2.65 | -17.4 | 34.7 | 0.72 | 47.6 | 12.9 | 2.9 | 14.1 | 1.31 | – |
| Butterworth command reducer only | 0.729 | 1.3 | -2.01 | -10.0 | 28.6 | 0.71 | 39.4 | 10.8 | 4.4 | 9.0 | 1.68 | – |
| learned: command history only | 0.716 | 0.2 | -2.06 | -7.9 | 16.6 | 0.47 | 19.9 | 3.3 | 0.5 | 2.7 | 2.16 | – |
| learned: decoder probs only | 0.762 | 0.3 | -1.96 | -7.4 | 40.0 | 0.66 | 56.5 | 16.5 | 4.9 | 8.7 | 1.25 | – |
| learned: probs + command (deployed) | 0.777 | 0.4 | -1.92 | -8.1 | 37.2 | 0.63 | 56.7 | 19.5 | 3.9 | 7.3 | 1.31 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S004.png)
