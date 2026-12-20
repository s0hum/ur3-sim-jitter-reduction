# Sim-in-the-loop jitter mitigation - S095

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.320; probsonly bal. acc 0.338; cmdonly bal. acc 0.330
- output: hard, threshold 0.5, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.978 | 123.4 | -3.65 | -17.6 | 14.5 | 0.33 | 45.3 | 30.8 | 13.5 | 23.4 | 0.62 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.912 | 27.7 | -2.79 | -13.2 | 9.9 | 0.32 | 34.1 | 24.2 | 9.3 | 9.5 | 1.11 | 0.0 |
| learned mitigator (this phase) | 0.889 | 15.4 | -2.50 | -11.2 | 17.3 | 0.48 | 36.0 | 18.7 | 15.9 | 9.5 | 0.73 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S095.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.980 | 163.5 | -3.74 | -18.1 | 14.5 | 0.33 | 45.3 | 30.8 | 13.5 | 23.4 | 0.62 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.912 | 36.8 | -2.83 | -13.4 | 9.9 | 0.32 | 34.2 | 24.3 | 9.3 | 9.5 | 1.10 | – |
| learned mitigator (this phase) | 0.889 | 20.4 | -2.50 | -11.3 | 17.3 | 0.48 | 36.0 | 18.7 | 15.9 | 9.5 | 0.73 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.978 | 132.7 | -3.62 | -17.6 | 14.5 | 0.33 | 45.3 | 30.8 | 13.5 | 23.4 | 0.62 | – |
| Butterworth command reducer only | 0.927 | 1.7 | -2.51 | -11.7 | 11.3 | 0.32 | 38.4 | 27.1 | 14.0 | 13.1 | 1.39 | – |
| learned: command history only | 0.731 | 0.6 | -1.81 | -9.4 | 5.8 | 0.44 | 12.7 | 6.9 | 5.1 | 2.9 | 1.34 | – |
| learned: decoder probs only | 0.831 | 0.7 | -2.10 | -9.7 | 23.7 | 0.59 | 39.3 | 15.6 | 12.6 | 5.7 | 0.34 | – |
| learned: probs + command (deployed) | 0.902 | 0.8 | -2.36 | -9.9 | 24.9 | 0.53 | 46.7 | 21.9 | 14.5 | 7.9 | 0.47 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S095.png)
