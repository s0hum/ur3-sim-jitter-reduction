# Sim-in-the-loop jitter mitigation - S023

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.376; probsonly bal. acc 0.363; cmdonly bal. acc 0.378
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.867 | 114.0 | -2.63 | -17.6 | 16.2 | 0.34 | 48.1 | 31.9 | 5.4 | 20.9 | 2.44 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.843 | 16.4 | -2.15 | -10.9 | 12.6 | 0.37 | 35.3 | 22.7 | 6.8 | 10.7 | 2.97 | 0.0 |
| learned mitigator (this phase) | 0.795 | 11.7 | -1.96 | -8.2 | 8.8 | 0.32 | 28.9 | 20.1 | 4.9 | 6.8 | 2.05 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S023.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.869 | 151.2 | -2.64 | -18.0 | 16.2 | 0.34 | 48.1 | 31.9 | 5.4 | 20.9 | 2.44 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.843 | 21.7 | -2.15 | -11.0 | 12.8 | 0.37 | 35.7 | 23.0 | 4.9 | 10.7 | 2.96 | – |
| learned mitigator (this phase) | 0.795 | 15.6 | -1.96 | -8.3 | 8.8 | 0.32 | 28.9 | 20.1 | 4.9 | 6.8 | 2.05 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.868 | 122.7 | -2.63 | -17.6 | 16.2 | 0.34 | 48.1 | 31.9 | 5.4 | 20.8 | 2.44 | – |
| Butterworth command reducer only | 0.828 | 1.6 | -1.95 | -10.0 | 13.3 | 0.34 | 39.1 | 25.8 | 8.3 | 12.1 | 2.32 | – |
| learned: command history only | 0.811 | 0.3 | -1.96 | -7.6 | 4.5 | 0.22 | 20.7 | 16.2 | 5.9 | 4.8 | 2.62 | – |
| learned: decoder probs only | 0.771 | 0.3 | -1.70 | -8.0 | 9.2 | 0.37 | 26.0 | 16.8 | 3.9 | 6.8 | 2.70 | – |
| learned: probs + command (deployed) | 0.801 | 0.3 | -1.97 | -7.5 | 8.8 | 0.32 | 29.2 | 20.4 | 4.4 | 6.3 | 2.05 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S023.png)
