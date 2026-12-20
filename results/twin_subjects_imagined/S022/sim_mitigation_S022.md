# Sim-in-the-loop jitter mitigation - S022

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.286; probsonly bal. acc 0.311; cmdonly bal. acc 0.261
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.885 | 124.1 | -2.56 | -17.6 | 16.3 | 0.36 | 45.2 | 28.9 | 8.9 | 22.4 | 1.25 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.845 | 30.9 | -2.26 | -13.0 | 12.8 | 0.36 | 37.0 | 24.3 | 11.7 | 12.9 | 1.83 | 0.0 |
| learned mitigator (this phase) | 0.806 | 21.7 | -2.11 | -10.4 | 11.3 | 0.38 | 28.3 | 17.0 | 5.6 | 5.2 | 1.87 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S022.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.887 | 164.6 | -2.68 | -17.9 | 16.3 | 0.36 | 45.2 | 28.9 | 8.9 | 22.4 | 1.25 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.845 | 41.0 | -2.27 | -13.2 | 12.9 | 0.36 | 37.3 | 24.4 | 11.7 | 12.9 | 1.81 | – |
| learned mitigator (this phase) | 0.806 | 28.8 | -2.19 | -10.4 | 11.3 | 0.38 | 28.3 | 17.0 | 5.6 | 5.2 | 1.87 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.886 | 133.5 | -2.55 | -17.5 | 16.3 | 0.36 | 45.2 | 28.9 | 8.9 | 22.4 | 1.25 | – |
| Butterworth command reducer only | 0.838 | 1.7 | -2.31 | -11.2 | 13.0 | 0.37 | 36.7 | 23.8 | 7.5 | 11.5 | 1.81 | – |
| learned: command history only | 0.784 | 0.2 | -1.60 | -7.9 | 1.8 | 0.12 | 13.2 | 11.4 | 0.9 | 2.4 | 3.08 | – |
| learned: decoder probs only | 0.868 | 0.2 | -1.70 | -5.5 | 8.5 | 0.26 | 35.7 | 27.2 | 2.8 | 3.6 | 1.25 | – |
| learned: probs + command (deployed) | 0.898 | 0.3 | -1.89 | -4.6 | 14.9 | 0.31 | 49.2 | 34.3 | 5.6 | 6.0 | 1.54 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S022.png)
