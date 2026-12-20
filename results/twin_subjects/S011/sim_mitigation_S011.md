# Sim-in-the-loop jitter mitigation - S011

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.193; probsonly bal. acc 0.204; cmdonly bal. acc 0.201
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.003 | 133.9 | -2.93 | -17.3 | 17.1 | 0.34 | 53.5 | 36.4 | 9.3 | 29.1 | 1.74 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.952 | 23.9 | -2.43 | -12.6 | 12.3 | 0.31 | 40.9 | 28.6 | 8.8 | 11.9 | 1.71 | 0.0 |
| learned mitigator (this phase) | 0.782 | 26.5 | -2.63 | -12.7 | 10.3 | 0.44 | 22.8 | 12.5 | 5.4 | 8.0 | 1.46 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S011.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.005 | 177.6 | -3.04 | -17.9 | 17.1 | 0.34 | 53.5 | 36.4 | 9.3 | 29.1 | 1.74 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.952 | 31.6 | -2.43 | -12.8 | 12.4 | 0.31 | 41.0 | 28.7 | 8.8 | 11.9 | 1.70 | – |
| learned mitigator (this phase) | 0.783 | 34.9 | -2.65 | -12.9 | 10.3 | 0.44 | 22.7 | 12.4 | 5.4 | 8.0 | 1.46 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.004 | 144.1 | -2.93 | -17.2 | 17.1 | 0.34 | 53.5 | 36.4 | 9.3 | 29.1 | 1.74 | – |
| Butterworth command reducer only | 0.960 | 3.3 | -2.44 | -12.0 | 15.8 | 0.34 | 48.1 | 32.3 | 19.0 | 22.5 | 1.90 | – |
| learned: command history only | 0.708 | 0.5 | -1.46 | -inf | 0.3 | 1.00 | 0.3 | 0.0 | 0.0 | 0.0 | 2.92 | – |
| learned: decoder probs only | 0.942 | 2.8 | -2.07 | -10.2 | 20.2 | 0.29 | 48.5 | 28.3 | 1.0 | 1.0 | 0.06 | – |
| learned: probs + command (deployed) | 0.941 | 5.5 | -2.26 | -11.5 | 23.8 | 0.35 | 56.9 | 33.0 | 11.2 | 6.1 | 0.97 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S011.png)
