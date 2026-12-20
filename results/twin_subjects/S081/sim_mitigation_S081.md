# Sim-in-the-loop jitter mitigation - S081

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.406; probsonly bal. acc 0.428; cmdonly bal. acc 0.367
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.804 | 113.9 | -3.12 | -17.6 | 30.6 | 0.54 | 56.3 | 25.7 | 6.3 | 22.3 | 1.32 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.767 | 22.2 | -2.29 | -12.7 | 25.3 | 0.57 | 44.4 | 19.0 | 7.3 | 14.3 | 1.72 | 0.0 |
| learned mitigator (this phase) | 0.733 | 18.1 | -1.88 | -10.9 | 28.8 | 0.57 | 49.3 | 20.4 | 2.4 | 11.2 | 1.75 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S081.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.806 | 151.1 | -3.12 | -18.0 | 30.6 | 0.54 | 56.3 | 25.7 | 6.3 | 22.3 | 1.32 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.767 | 29.4 | -2.29 | -12.9 | 25.6 | 0.57 | 44.8 | 19.3 | 6.8 | 14.3 | 1.71 | – |
| learned mitigator (this phase) | 0.733 | 24.0 | -1.88 | -11.0 | 28.8 | 0.57 | 49.2 | 20.5 | 2.4 | 11.2 | 1.75 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.805 | 122.5 | -3.11 | -17.7 | 30.6 | 0.54 | 56.3 | 25.7 | 6.3 | 22.3 | 1.32 | – |
| Butterworth command reducer only | 0.769 | 1.6 | -2.26 | -10.6 | 26.1 | 0.54 | 48.4 | 22.3 | 6.3 | 15.3 | 1.64 | – |
| learned: command history only | 0.731 | 0.2 | -1.66 | -7.4 | 12.4 | 0.43 | 19.6 | 7.3 | 2.0 | 4.4 | 3.08 | – |
| learned: decoder probs only | 0.735 | 0.3 | -1.81 | -7.5 | 35.6 | 0.63 | 53.7 | 18.1 | 1.0 | 9.7 | 1.76 | – |
| learned: probs + command (deployed) | 0.755 | 0.4 | -1.88 | -7.7 | 34.5 | 0.61 | 55.4 | 20.9 | 2.4 | 10.4 | 1.72 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S081.png)
