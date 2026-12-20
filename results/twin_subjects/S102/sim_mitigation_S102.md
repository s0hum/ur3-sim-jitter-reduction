# Sim-in-the-loop jitter mitigation - S102

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.449; probsonly bal. acc 0.459; cmdonly bal. acc 0.435
- output: hard, threshold 0.5, low-pass 1.50 Hz (0.75 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.988 | 132.8 | -3.51 | -17.3 | 4.8 | 0.10 | 52.0 | 47.2 | 6.8 | 23.0 | 1.44 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.913 | 17.7 | -2.42 | -12.5 | 2.4 | 0.08 | 34.2 | 31.8 | 17.1 | 12.8 | 1.86 | 0.0 |
| learned mitigator (this phase) | 0.900 | 15.5 | -2.38 | -13.1 | 0.2 | 0.01 | 37.5 | 37.3 | 14.6 | 11.2 | 2.16 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S102.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.990 | 176.1 | -3.48 | -17.6 | 4.8 | 0.10 | 52.0 | 47.2 | 6.8 | 23.0 | 1.44 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.913 | 23.0 | -2.43 | -12.6 | 2.5 | 0.08 | 34.5 | 32.0 | 16.6 | 12.8 | 1.84 | – |
| learned mitigator (this phase) | 0.900 | 19.8 | -2.39 | -13.3 | 0.2 | 0.00 | 37.5 | 37.3 | 14.6 | 11.2 | 2.16 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.988 | 142.9 | -3.51 | -17.3 | 4.8 | 0.10 | 52.0 | 47.2 | 6.8 | 23.0 | 1.44 | – |
| Butterworth command reducer only | 0.950 | 3.2 | -2.47 | -11.7 | 4.2 | 0.10 | 46.0 | 41.7 | 20.5 | 18.2 | 1.56 | – |
| learned: command history only | 0.870 | 3.1 | -2.32 | -11.2 | 1.8 | 0.07 | 29.7 | 27.9 | 12.2 | 7.0 | 2.26 | – |
| learned: decoder probs only | 0.889 | 3.1 | -2.40 | -12.1 | 0.0 | 0.00 | 36.1 | 36.1 | 12.2 | 6.8 | – | – |
| learned: probs + command (deployed) | 0.925 | 4.0 | -2.35 | -12.3 | 0.2 | 0.00 | 46.1 | 45.9 | 16.6 | 11.2 | 2.16 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S102.png)
