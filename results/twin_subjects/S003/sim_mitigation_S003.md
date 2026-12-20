# Sim-in-the-loop jitter mitigation - S003

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.239; probsonly bal. acc 0.252; cmdonly bal. acc 0.309
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.031 | 133.7 | -2.69 | -17.4 | 31.4 | 0.38 | 74.8 | 43.4 | 7.9 | 25.3 | 0.80 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 1.014 | 31.1 | -2.62 | -13.0 | 19.5 | 0.29 | 57.5 | 38.0 | 8.9 | 10.7 | 2.04 | 0.0 |
| learned mitigator (this phase) | 0.990 | 28.0 | -2.74 | -14.3 | 18.0 | 0.29 | 54.2 | 36.2 | 14.5 | 11.0 | 1.90 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S003.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.033 | 177.2 | -2.69 | -17.9 | 31.4 | 0.38 | 74.8 | 43.4 | 7.9 | 25.3 | 0.80 | – |
| Butterworth reducer + decision filter (Phase 5) | 1.014 | 41.2 | -2.64 | -13.3 | 19.6 | 0.29 | 57.7 | 38.1 | 9.8 | 10.7 | 2.03 | – |
| learned mitigator (this phase) | 0.990 | 36.6 | -2.75 | -14.5 | 18.0 | 0.29 | 54.3 | 36.2 | 14.5 | 11.0 | 1.90 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.031 | 143.8 | -2.69 | -17.4 | 31.4 | 0.38 | 74.8 | 43.4 | 7.9 | 25.3 | 0.80 | – |
| Butterworth command reducer only | 0.999 | 3.2 | -2.54 | -12.6 | 28.3 | 0.38 | 68.3 | 40.0 | 19.1 | 20.3 | 0.86 | – |
| learned: command history only | 1.051 | 9.2 | -2.68 | -13.3 | 29.6 | 0.35 | 77.7 | 48.1 | 27.5 | 22.4 | 1.61 | – |
| learned: decoder probs only | 1.188 | 7.5 | -2.57 | -12.0 | 30.6 | 0.31 | 97.3 | 66.8 | 18.2 | 15.3 | 0.98 | – |
| learned: probs + command (deployed) | 0.974 | 7.1 | -2.80 | -12.9 | 17.4 | 0.29 | 53.1 | 35.7 | 15.4 | 10.3 | 2.47 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S003.png)
