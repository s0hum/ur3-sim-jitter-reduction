# Sim-in-the-loop jitter mitigation - S062

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.526; probsonly bal. acc 0.540; cmdonly bal. acc 0.499
- output: soft, low-pass 1.00 Hz (0.5 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.760 | 100.2 | -3.10 | -17.6 | 30.9 | 0.59 | 51.8 | 20.9 | 10.7 | 17.9 | 1.74 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.716 | 21.5 | -2.49 | -11.9 | 20.2 | 0.60 | 34.0 | 13.7 | 6.8 | 8.2 | 1.96 | 0.0 |
| learned mitigator (this phase) | 0.655 | 15.3 | -2.16 | -10.9 | 25.0 | 0.70 | 36.0 | 11.0 | 6.8 | 8.0 | 1.53 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S062.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.761 | 132.8 | -3.24 | -18.3 | 30.9 | 0.59 | 51.8 | 20.9 | 10.7 | 17.9 | 1.74 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.715 | 28.5 | -2.49 | -12.1 | 20.4 | 0.60 | 34.2 | 13.8 | 6.8 | 8.2 | 1.94 | – |
| learned mitigator (this phase) | 0.655 | 20.3 | -2.16 | -11.0 | 25.1 | 0.70 | 36.0 | 11.0 | 6.8 | 8.0 | 1.53 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.760 | 107.8 | -3.12 | -17.7 | 30.9 | 0.59 | 51.8 | 20.9 | 10.7 | 17.9 | 1.74 | – |
| Butterworth command reducer only | 0.738 | 1.4 | -2.30 | -10.4 | 27.2 | 0.56 | 48.1 | 20.9 | 8.3 | 13.1 | 1.99 | – |
| learned: command history only | 0.690 | 0.7 | -2.25 | -7.0 | 21.0 | 0.60 | 34.8 | 13.8 | 7.8 | 9.5 | 2.37 | – |
| learned: decoder probs only | 0.660 | 0.6 | -1.98 | -8.8 | 25.5 | 0.67 | 38.5 | 13.1 | 5.4 | 6.8 | 1.56 | – |
| learned: probs + command (deployed) | 0.644 | 0.6 | -2.04 | -8.7 | 27.1 | 0.73 | 36.6 | 9.5 | 6.8 | 7.3 | 1.19 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S062.png)
