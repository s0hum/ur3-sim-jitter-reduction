# Sim-in-the-loop jitter mitigation - S010

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.187; probsonly bal. acc 0.181; cmdonly bal. acc 0.190
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.990 | 133.1 | -2.54 | -16.8 | 29.0 | 0.38 | 73.9 | 44.9 | 10.7 | 32.0 | 0.74 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.948 | 24.6 | -2.09 | -10.5 | 18.7 | 0.35 | 55.1 | 36.5 | 8.3 | 10.7 | 1.23 | 0.0 |
| learned mitigator (this phase) | 0.726 | 10.4 | -1.63 | -13.3 | 2.1 | 0.61 | 3.5 | 1.4 | 2.4 | 1.0 | 1.80 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S010.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.993 | 176.5 | -2.58 | -17.7 | 29.0 | 0.38 | 73.9 | 44.9 | 10.7 | 32.0 | 0.74 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.948 | 32.6 | -2.09 | -10.6 | 18.7 | 0.35 | 55.1 | 36.5 | 8.3 | 10.7 | 1.23 | – |
| learned mitigator (this phase) | 0.726 | 13.7 | -1.63 | -13.5 | 2.1 | 0.61 | 3.5 | 1.4 | 2.4 | 1.0 | 1.80 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.991 | 143.2 | -2.53 | -16.6 | 29.0 | 0.38 | 73.9 | 44.9 | 10.7 | 32.0 | 0.74 | – |
| Butterworth command reducer only | 0.885 | 0.5 | -2.07 | -8.4 | 24.8 | 0.38 | 64.0 | 39.3 | 11.7 | 14.1 | 0.42 | – |
| learned: command history only | 0.760 | 3.3 | -1.84 | -12.0 | 9.3 | 0.40 | 18.0 | 8.7 | 5.9 | 0.0 | 1.52 | – |
| learned: decoder probs only | 0.843 | 4.3 | -2.32 | -12.3 | 10.6 | 0.38 | 31.5 | 20.9 | 6.8 | 2.2 | 1.61 | – |
| learned: probs + command (deployed) | 0.823 | 4.3 | -2.40 | -12.1 | 14.3 | 0.49 | 30.8 | 16.5 | 10.7 | 2.4 | 0.97 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S010.png)
