# Sim-in-the-loop jitter mitigation - S105

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.191; probsonly bal. acc 0.193; cmdonly bal. acc 0.270
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.013 | 124.4 | -2.57 | -15.2 | 16.0 | 0.28 | 58.4 | 42.4 | 8.3 | 27.9 | 1.87 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.950 | 24.3 | -2.31 | -11.2 | 7.5 | 0.21 | 36.8 | 29.3 | 9.3 | 8.0 | 1.94 | 0.0 |
| learned mitigator (this phase) | 0.766 | 15.2 | -2.89 | -13.6 | 3.4 | 0.23 | 14.5 | 11.1 | 5.9 | 5.3 | 2.92 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S105.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.015 | 165.0 | -2.69 | -17.9 | 16.0 | 0.28 | 58.4 | 42.4 | 8.3 | 27.9 | 1.87 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.951 | 32.2 | -2.32 | -11.4 | 7.6 | 0.21 | 37.0 | 29.4 | 9.3 | 8.0 | 1.93 | – |
| learned mitigator (this phase) | 0.767 | 19.9 | -2.91 | -13.7 | 3.4 | 0.23 | 14.5 | 11.1 | 5.9 | 5.3 | 2.92 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.014 | 133.8 | -2.57 | -15.1 | 16.0 | 0.28 | 58.4 | 42.5 | 8.3 | 27.9 | 1.87 | – |
| Butterworth command reducer only | 0.967 | 1.7 | -2.26 | -10.5 | 12.8 | 0.26 | 51.7 | 38.8 | 12.2 | 15.5 | 2.07 | – |
| learned: command history only | 0.991 | 9.7 | -2.52 | -13.9 | 19.1 | 0.32 | 61.7 | 42.5 | 23.4 | 38.8 | 1.25 | – |
| learned: decoder probs only | 0.789 | 3.8 | -1.93 | -12.1 | 5.9 | 0.38 | 26.0 | 20.1 | 3.9 | 1.9 | 1.03 | – |
| learned: probs + command (deployed) | 0.833 | 5.1 | -2.40 | -12.3 | 8.5 | 0.27 | 37.2 | 28.7 | 7.3 | 7.8 | 2.21 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S105.png)
