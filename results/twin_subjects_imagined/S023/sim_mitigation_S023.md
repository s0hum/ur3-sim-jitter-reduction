# Sim-in-the-loop jitter mitigation - S023

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.322; probsonly bal. acc 0.331; cmdonly bal. acc 0.327
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.802 | 90.4 | -3.12 | -inf | 16.1 | 0.47 | 34.8 | 18.7 | 8.8 | 13.1 | 1.25 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.751 | 13.3 | -1.80 | -8.9 | 12.3 | 0.48 | 26.1 | 13.8 | 3.4 | 5.1 | 2.15 | 0.0 |
| learned mitigator (this phase) | 0.782 | 17.7 | -1.82 | -9.9 | 12.7 | 0.41 | 29.6 | 17.0 | 4.4 | 6.3 | 1.94 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S023.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.804 | 119.8 | -3.39 | -18.2 | 16.1 | 0.47 | 34.8 | 18.7 | 8.8 | 13.1 | 1.25 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.751 | 17.6 | -1.80 | -9.0 | 12.3 | 0.48 | 26.0 | 13.7 | 3.4 | 5.1 | 2.15 | – |
| learned mitigator (this phase) | 0.782 | 23.4 | -1.82 | -10.1 | 12.7 | 0.41 | 29.7 | 17.0 | 4.4 | 6.3 | 1.94 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.803 | 97.2 | -3.12 | -inf | 16.1 | 0.47 | 34.8 | 18.7 | 8.8 | 13.1 | 1.25 | – |
| Butterworth command reducer only | 0.763 | 0.8 | -1.94 | -9.5 | 13.9 | 0.45 | 30.5 | 16.6 | 5.4 | 8.2 | 1.58 | – |
| learned: command history only | 0.779 | 0.3 | -1.75 | -7.5 | 16.5 | 0.46 | 35.0 | 18.5 | 4.9 | 5.8 | 2.12 | – |
| learned: decoder probs only | 0.753 | 0.3 | -1.90 | -7.8 | 24.8 | 0.59 | 41.0 | 16.2 | 4.4 | 6.1 | 1.04 | – |
| learned: probs + command (deployed) | 0.790 | 0.4 | -1.79 | -8.2 | 15.5 | 0.43 | 34.6 | 19.1 | 4.9 | 6.5 | 1.81 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S023.png)
