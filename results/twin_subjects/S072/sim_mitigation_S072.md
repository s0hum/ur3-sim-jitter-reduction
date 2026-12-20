# Sim-in-the-loop jitter mitigation - S072

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.310; probsonly bal. acc 0.325; cmdonly bal. acc 0.285
- output: hard, threshold 0.5, low-pass 0.70 Hz (0.35 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.893 | 115.0 | -2.73 | -17.2 | 33.5 | 0.57 | 56.4 | 22.8 | 12.2 | 24.7 | 1.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.824 | 31.5 | -2.20 | -12.2 | 25.0 | 0.61 | 39.7 | 14.7 | 14.1 | 12.4 | 0.60 | 0.0 |
| learned mitigator (this phase) | 0.790 | 25.9 | -2.33 | -13.0 | 48.1 | 0.79 | 61.7 | 13.7 | 13.2 | 10.2 | 0.80 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S072.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.895 | 152.4 | -2.85 | -17.9 | 33.5 | 0.57 | 56.4 | 22.8 | 12.2 | 24.7 | 1.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.825 | 41.8 | -2.20 | -12.5 | 25.0 | 0.61 | 39.7 | 14.7 | 14.1 | 12.4 | 0.60 | – |
| learned mitigator (this phase) | 0.790 | 34.3 | -2.38 | -13.0 | 48.1 | 0.78 | 61.9 | 13.7 | 13.2 | 10.2 | 0.79 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.893 | 123.7 | -2.73 | -17.1 | 33.5 | 0.57 | 56.4 | 22.8 | 12.2 | 24.7 | 1.00 | – |
| Butterworth command reducer only | 0.822 | 0.9 | -2.08 | -9.2 | 33.2 | 0.62 | 51.1 | 17.9 | 11.2 | 12.8 | 0.47 | – |
| learned: command history only | 0.714 | 0.9 | -2.28 | -9.2 | 14.4 | 0.87 | 16.6 | 2.2 | 5.4 | 3.4 | 0.66 | – |
| learned: decoder probs only | 0.807 | 1.2 | -2.45 | -7.2 | 61.2 | 0.82 | 75.2 | 14.0 | 12.7 | 9.7 | 0.20 | – |
| learned: probs + command (deployed) | 0.807 | 1.3 | -2.35 | -8.3 | 61.1 | 0.83 | 73.9 | 12.8 | 11.2 | 10.2 | 0.49 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S072.png)
