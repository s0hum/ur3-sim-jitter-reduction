# Sim-in-the-loop jitter mitigation - S093

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.265; probsonly bal. acc 0.274; cmdonly bal. acc 0.322
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.912 | 85.6 | -2.37 | -17.1 | 18.2 | 0.33 | 47.2 | 29.0 | 7.3 | 12.4 | 1.81 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.884 | 29.6 | -2.18 | -12.5 | 15.7 | 0.32 | 41.9 | 26.2 | 6.8 | 10.4 | 1.15 | 0.0 |
| learned mitigator (this phase) | 0.954 | 35.8 | -2.79 | -14.1 | 31.2 | 0.49 | 64.4 | 33.2 | 14.6 | 23.0 | 1.11 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S093.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.913 | 113.5 | -2.56 | -17.7 | 18.2 | 0.33 | 47.2 | 29.0 | 7.3 | 12.4 | 1.81 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.884 | 39.3 | -2.19 | -12.6 | 15.7 | 0.32 | 42.1 | 26.3 | 6.8 | 10.4 | 1.15 | – |
| learned mitigator (this phase) | 0.954 | 46.9 | -2.80 | -14.4 | 31.3 | 0.49 | 64.4 | 33.2 | 14.6 | 23.0 | 1.10 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.912 | 92.1 | -2.37 | -17.2 | 18.2 | 0.33 | 47.2 | 29.1 | 7.3 | 12.4 | 1.81 | – |
| Butterworth command reducer only | 0.894 | 1.2 | -2.08 | -10.7 | 16.5 | 0.32 | 43.8 | 27.2 | 7.8 | 11.4 | 2.93 | – |
| learned: command history only | 0.956 | 5.4 | -2.29 | -13.5 | 21.8 | 0.33 | 57.4 | 35.6 | 8.3 | 12.4 | 1.99 | – |
| learned: decoder probs only | 1.096 | 7.9 | -2.52 | -9.8 | 33.0 | 0.41 | 81.4 | 48.4 | 8.8 | 18.7 | 0.95 | – |
| learned: probs + command (deployed) | 1.013 | 8.2 | -2.68 | -10.5 | 39.9 | 0.52 | 77.2 | 37.3 | 11.2 | 19.9 | 1.26 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S093.png)
