# Sim-in-the-loop jitter mitigation - S039

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.292; probsonly bal. acc 0.291; cmdonly bal. acc 0.302
- output: hard, threshold 0.3, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.982 | 135.8 | -3.15 | -17.5 | 30.1 | 0.46 | 65.6 | 35.5 | 11.7 | 30.1 | 1.50 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.939 | 18.1 | -2.88 | -12.1 | 27.3 | 0.51 | 54.3 | 27.0 | 12.7 | 18.4 | 1.99 | 0.0 |
| learned mitigator (this phase) | 0.912 | 18.3 | -2.37 | -10.8 | 27.6 | 0.47 | 59.2 | 31.6 | 13.2 | 13.6 | 0.70 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S039.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.984 | 180.1 | -3.26 | -18.0 | 30.1 | 0.46 | 65.6 | 35.5 | 11.7 | 30.1 | 1.50 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.939 | 23.9 | -2.86 | -12.3 | 27.4 | 0.51 | 54.6 | 27.2 | 12.7 | 18.4 | 1.97 | – |
| learned mitigator (this phase) | 0.912 | 24.2 | -2.38 | -11.0 | 27.6 | 0.47 | 59.2 | 31.6 | 12.7 | 13.6 | 0.70 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.982 | 146.1 | -3.14 | -17.4 | 30.1 | 0.46 | 65.6 | 35.4 | 11.7 | 30.1 | 1.50 | – |
| Butterworth command reducer only | 0.941 | 3.3 | -2.59 | -12.2 | 28.2 | 0.48 | 59.6 | 31.4 | 21.5 | 24.5 | 1.60 | – |
| learned: command history only | 0.927 | 0.9 | -2.24 | -9.4 | 23.8 | 0.44 | 54.1 | 30.2 | 15.1 | 14.8 | 1.61 | – |
| learned: decoder probs only | 0.913 | 0.9 | -2.37 | -10.4 | 31.1 | 0.53 | 59.9 | 28.8 | 11.7 | 12.4 | 1.18 | – |
| learned: probs + command (deployed) | 0.939 | 1.1 | -2.30 | -9.7 | 31.5 | 0.48 | 66.1 | 34.6 | 14.1 | 13.3 | 0.67 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S039.png)
