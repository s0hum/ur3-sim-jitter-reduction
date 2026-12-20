# Sim-in-the-loop jitter mitigation - S028

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.393; probsonly bal. acc 0.394; cmdonly bal. acc 0.355
- output: hard, threshold 0.6, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.791 | 116.1 | -3.37 | -17.5 | 37.6 | 0.68 | 51.6 | 14.0 | 8.8 | 18.9 | 1.24 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.759 | 27.3 | -2.34 | -12.5 | 31.9 | 0.70 | 42.7 | 10.8 | 9.8 | 11.4 | 1.58 | 0.0 |
| learned mitigator (this phase) | 0.732 | 17.6 | -2.45 | -11.0 | 28.2 | 0.78 | 36.2 | 7.9 | 8.8 | 7.5 | 1.01 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S028.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.793 | 154.0 | -3.48 | -17.9 | 37.6 | 0.68 | 51.6 | 14.0 | 8.8 | 18.9 | 1.24 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.758 | 36.1 | -2.35 | -12.7 | 32.1 | 0.69 | 43.1 | 10.9 | 9.3 | 11.4 | 1.56 | – |
| learned mitigator (this phase) | 0.732 | 23.4 | -2.45 | -11.2 | 28.3 | 0.78 | 36.2 | 7.9 | 8.8 | 7.5 | 1.01 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.792 | 124.9 | -3.38 | -17.4 | 37.6 | 0.68 | 51.6 | 14.0 | 8.8 | 18.9 | 1.24 | – |
| Butterworth command reducer only | 0.756 | 1.6 | -2.19 | -10.7 | 31.9 | 0.70 | 42.7 | 10.8 | 8.8 | 11.2 | 1.67 | – |
| learned: command history only | 0.736 | 0.4 | -2.04 | -9.3 | 10.0 | 0.39 | 14.4 | 4.4 | 3.9 | 0.5 | 1.87 | – |
| learned: decoder probs only | 0.736 | 0.5 | -1.89 | -8.7 | 29.3 | 0.89 | 34.5 | 5.2 | 3.9 | 4.6 | 1.66 | – |
| learned: probs + command (deployed) | 0.758 | 0.7 | -2.22 | -9.5 | 35.6 | 0.81 | 45.4 | 9.7 | 8.3 | 6.3 | 0.85 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S028.png)
