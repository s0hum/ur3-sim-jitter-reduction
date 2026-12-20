# Sim-in-the-loop jitter mitigation - S083

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.379; probsonly bal. acc 0.414; cmdonly bal. acc 0.372
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.781 | 99.1 | -2.31 | -17.1 | 29.2 | 0.55 | 49.1 | 19.9 | 0.9 | 16.7 | 1.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.767 | 10.7 | -2.03 | -11.1 | 22.1 | 0.56 | 36.8 | 14.7 | 3.3 | 9.1 | 2.09 | 0.0 |
| learned mitigator (this phase) | 0.722 | 18.7 | -1.98 | -8.9 | 45.6 | 0.83 | 55.3 | 9.6 | 8.4 | 9.3 | 1.95 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S083.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.783 | 131.4 | -2.47 | -17.5 | 29.2 | 0.55 | 49.1 | 19.9 | 0.9 | 16.7 | 1.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.767 | 13.9 | -2.03 | -11.2 | 22.3 | 0.57 | 37.1 | 14.8 | 3.3 | 9.1 | 2.07 | – |
| learned mitigator (this phase) | 0.722 | 24.8 | -1.98 | -9.0 | 45.6 | 0.83 | 55.3 | 9.6 | 8.4 | 9.3 | 1.95 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.782 | 106.7 | -2.31 | -17.2 | 29.2 | 0.55 | 49.1 | 19.9 | 0.9 | 16.7 | 1.75 | – |
| Butterworth command reducer only | 0.760 | 1.4 | -2.05 | -10.3 | 24.9 | 0.59 | 40.1 | 15.3 | 3.7 | 11.7 | 2.00 | – |
| learned: command history only | 0.741 | 0.3 | -1.74 | -6.8 | 22.0 | 0.65 | 33.2 | 11.2 | 2.8 | 7.9 | 2.58 | – |
| learned: decoder probs only | 0.730 | 0.3 | -1.99 | -6.6 | 49.9 | 0.82 | 60.2 | 10.3 | 6.5 | 10.3 | 1.95 | – |
| learned: probs + command (deployed) | 0.726 | 0.3 | -2.02 | -6.8 | 51.7 | 0.81 | 63.2 | 11.5 | 7.0 | 10.7 | 1.95 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S083.png)
