# Sim-in-the-loop jitter mitigation - S091

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.322; probsonly bal. acc 0.320; cmdonly bal. acc 0.282
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.903 | 122.2 | -3.37 | -17.4 | 24.5 | 0.43 | 61.9 | 37.3 | 12.7 | 22.3 | 0.62 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.892 | 27.6 | -2.32 | -12.5 | 22.1 | 0.42 | 57.3 | 35.2 | 11.2 | 14.1 | 1.71 | 0.0 |
| learned mitigator (this phase) | 0.819 | 28.6 | -2.38 | -14.6 | 22.2 | 0.44 | 47.7 | 25.5 | 15.6 | 11.6 | 1.17 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S091.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.905 | 161.9 | -3.38 | -18.0 | 24.5 | 0.43 | 61.9 | 37.3 | 12.7 | 22.3 | 0.62 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.892 | 36.6 | -2.32 | -12.7 | 22.3 | 0.42 | 57.6 | 35.3 | 10.2 | 14.1 | 1.70 | – |
| learned mitigator (this phase) | 0.819 | 37.6 | -2.39 | -14.9 | 22.3 | 0.44 | 47.8 | 25.5 | 15.6 | 11.6 | 1.17 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.903 | 131.4 | -3.37 | -17.4 | 24.5 | 0.43 | 61.9 | 37.3 | 12.7 | 22.3 | 0.62 | – |
| Butterworth command reducer only | 0.860 | 1.7 | -2.32 | -10.6 | 21.7 | 0.42 | 55.3 | 33.5 | 13.2 | 15.8 | 0.98 | – |
| learned: command history only | 0.921 | 6.8 | -2.58 | -12.2 | 28.3 | 0.45 | 69.6 | 41.3 | 15.6 | 15.8 | 0.82 | – |
| learned: decoder probs only | 0.854 | 7.2 | -2.46 | -12.8 | 28.0 | 0.45 | 65.2 | 37.1 | 12.7 | 11.6 | 0.62 | – |
| learned: probs + command (deployed) | 0.839 | 7.0 | -2.40 | -13.2 | 27.0 | 0.44 | 62.9 | 35.8 | 15.6 | 11.9 | 0.26 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S091.png)
