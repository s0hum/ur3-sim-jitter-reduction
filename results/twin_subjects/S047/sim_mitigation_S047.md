# Sim-in-the-loop jitter mitigation - S047

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.361; probsonly bal. acc 0.384; cmdonly bal. acc 0.282
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.982 | 135.8 | -2.73 | -17.5 | 22.5 | 0.34 | 73.2 | 50.7 | 12.2 | 26.7 | 0.62 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.880 | 28.2 | -2.93 | -13.4 | 24.4 | 0.44 | 59.2 | 34.7 | 10.7 | 10.2 | 1.03 | 0.0 |
| learned mitigator (this phase) | 0.798 | 26.4 | -3.05 | -14.4 | 24.9 | 0.56 | 44.5 | 19.7 | 9.3 | 11.6 | 0.78 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S047.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.985 | 180.1 | -2.72 | -18.1 | 22.5 | 0.34 | 73.2 | 50.7 | 12.2 | 26.7 | 0.62 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.880 | 37.4 | -2.94 | -13.6 | 24.5 | 0.44 | 59.4 | 34.8 | 9.8 | 10.2 | 1.02 | – |
| learned mitigator (this phase) | 0.798 | 34.5 | -3.08 | -14.7 | 24.9 | 0.56 | 44.6 | 19.7 | 9.3 | 11.6 | 0.77 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.983 | 146.1 | -2.73 | -17.4 | 22.5 | 0.34 | 73.2 | 50.7 | 12.2 | 26.7 | 0.62 | – |
| Butterworth command reducer only | 0.904 | 1.9 | -2.40 | -11.6 | 21.9 | 0.38 | 61.8 | 39.9 | 14.1 | 15.8 | 0.74 | – |
| learned: command history only | 0.932 | 9.7 | -2.59 | -13.6 | 29.1 | 0.42 | 70.5 | 41.4 | 21.0 | 33.0 | 0.92 | – |
| learned: decoder probs only | 0.996 | 7.6 | -2.61 | -12.8 | 34.9 | 0.42 | 83.5 | 48.6 | 20.5 | 15.0 | 0.34 | – |
| learned: probs + command (deployed) | 0.854 | 7.7 | -2.68 | -13.3 | 28.7 | 0.48 | 59.6 | 30.9 | 10.7 | 14.5 | 0.88 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S047.png)
