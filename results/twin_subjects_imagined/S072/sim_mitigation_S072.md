# Sim-in-the-loop jitter mitigation - S072

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.605; probsonly bal. acc 0.605; cmdonly bal. acc 0.554
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.896 | 96.0 | -2.50 | -16.7 | 39.3 | 0.52 | 77.5 | 38.1 | 7.2 | 17.6 | 0.88 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.847 | 32.0 | -2.28 | -12.2 | 32.3 | 0.48 | 67.8 | 35.5 | 11.6 | 14.2 | 1.21 | 0.0 |
| learned mitigator (this phase) | 0.759 | 24.9 | -2.32 | -11.1 | 27.5 | 0.56 | 51.2 | 23.6 | 2.9 | 9.7 | 1.79 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S072.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.897 | 127.3 | -2.54 | -17.6 | 39.3 | 0.52 | 77.5 | 38.1 | 7.2 | 17.6 | 0.88 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.847 | 42.4 | -2.28 | -12.4 | 32.3 | 0.48 | 67.8 | 35.5 | 11.6 | 14.2 | 1.21 | – |
| learned mitigator (this phase) | 0.758 | 33.1 | -2.32 | -11.3 | 27.6 | 0.56 | 51.2 | 23.6 | 2.9 | 9.7 | 1.79 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.896 | 103.3 | -2.50 | -16.6 | 39.3 | 0.52 | 77.5 | 38.1 | 7.2 | 17.6 | 0.88 | – |
| Butterworth command reducer only | 0.868 | 0.8 | -2.13 | -9.1 | 35.8 | 0.48 | 74.8 | 39.0 | 11.1 | 15.7 | 1.15 | – |
| learned: command history only | 0.797 | 0.3 | -1.97 | -7.9 | 26.0 | 0.45 | 57.8 | 31.8 | 7.7 | 11.3 | 1.68 | – |
| learned: decoder probs only | 0.848 | 0.3 | -2.16 | -8.0 | 34.8 | 0.58 | 61.1 | 26.3 | 5.2 | 9.4 | 1.58 | – |
| learned: probs + command (deployed) | 0.821 | 0.3 | -2.05 | -8.0 | 36.2 | 0.59 | 63.4 | 27.2 | 5.7 | 10.6 | 1.73 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S072.png)
