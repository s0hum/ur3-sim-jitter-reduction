# Sim-in-the-loop jitter mitigation - S057

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.178; probsonly bal. acc 0.188; cmdonly bal. acc 0.198
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.021 | 144.1 | -2.50 | -17.6 | 13.5 | 0.17 | 71.6 | 58.2 | 6.5 | 30.5 | 1.49 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.950 | 25.2 | -2.15 | -10.0 | 8.9 | 0.15 | 47.8 | 38.9 | 8.9 | 9.8 | 0.36 | 0.0 |
| learned mitigator (this phase) | 0.737 | 11.1 | -2.04 | -13.5 | 1.3 | 0.16 | 5.0 | 3.6 | 4.2 | 2.6 | 1.78 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S057.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.024 | 191.0 | -2.53 | -18.1 | 13.5 | 0.17 | 71.6 | 58.2 | 6.5 | 30.5 | 1.49 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.950 | 33.4 | -2.15 | -10.1 | 8.9 | 0.15 | 47.8 | 38.9 | 8.9 | 9.8 | 0.36 | – |
| learned mitigator (this phase) | 0.737 | 14.4 | -2.00 | -13.6 | 1.3 | 0.16 | 5.0 | 3.6 | 4.2 | 2.6 | 1.78 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.022 | 155.0 | -2.49 | -17.4 | 13.5 | 0.17 | 71.6 | 58.2 | 6.5 | 30.5 | 1.49 | – |
| Butterworth command reducer only | 0.912 | 0.5 | -2.15 | -9.5 | 9.5 | 0.15 | 52.7 | 43.2 | 12.6 | 14.8 | 2.00 | – |
| learned: command history only | 1.038 | 9.2 | -2.50 | -14.1 | 16.9 | 0.21 | 73.9 | 57.0 | 19.1 | 32.4 | 1.91 | – |
| learned: decoder probs only | 0.707 | 1.1 | -1.60 | -12.7 | 1.7 | 0.75 | 2.3 | 0.6 | 1.4 | 0.5 | 1.99 | – |
| learned: probs + command (deployed) | 0.759 | 3.4 | -2.00 | -12.7 | 3.3 | 0.20 | 8.9 | 5.6 | 7.5 | 3.1 | 1.78 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S057.png)
