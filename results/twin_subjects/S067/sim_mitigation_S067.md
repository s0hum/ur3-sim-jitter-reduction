# Sim-in-the-loop jitter mitigation - S067

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.191; probsonly bal. acc 0.224; cmdonly bal. acc 0.258
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.763 | 36.7 | -2.08 | -16.6 | 3.4 | 0.33 | 10.7 | 7.2 | 1.5 | 1.5 | 1.56 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.763 | 10.2 | -1.73 | -9.6 | 2.5 | 0.27 | 9.8 | 7.3 | 1.5 | 0.7 | 2.46 | 0.0 |
| learned mitigator (this phase) | 0.749 | 2.1 | -1.63 | -12.9 | 1.8 | 0.32 | 6.4 | 4.7 | 2.0 | 1.2 | 1.91 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S067.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.764 | 48.6 | -2.52 | -18.0 | 3.4 | 0.33 | 10.7 | 7.2 | 1.5 | 1.5 | 1.56 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.763 | 13.5 | -1.73 | -9.5 | 2.5 | 0.27 | 9.8 | 7.3 | 1.5 | 0.7 | 2.46 | – |
| learned mitigator (this phase) | 0.749 | 2.2 | -1.62 | -12.8 | 1.7 | 0.32 | 6.4 | 4.7 | 2.0 | 1.2 | 1.91 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.763 | 39.4 | -2.08 | -16.6 | 3.4 | 0.33 | 10.7 | 7.2 | 1.5 | 1.5 | 1.56 | – |
| Butterworth command reducer only | 0.759 | 0.3 | -1.73 | -9.4 | 2.7 | 0.29 | 10.0 | 7.3 | 1.5 | 0.7 | 2.34 | – |
| learned: command history only | 1.197 | 3.6 | -2.46 | -0.9 | 24.9 | 0.25 | 96.2 | 71.3 | 2.4 | 5.1 | 0.77 | – |
| learned: decoder probs only | 1.022 | 4.2 | -2.18 | -11.8 | 15.3 | 0.21 | 51.4 | 36.1 | 6.8 | 2.4 | 1.52 | – |
| learned: probs + command (deployed) | 0.755 | 2.4 | -1.71 | -12.8 | 1.6 | 0.30 | 6.2 | 4.7 | 2.9 | 1.2 | 1.31 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S067.png)
