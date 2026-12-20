# Sim-in-the-loop jitter mitigation - S042

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.392; probsonly bal. acc 0.389; cmdonly bal. acc 0.280
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.910 | 125.9 | -2.84 | -17.5 | 23.3 | 0.43 | 56.3 | 33.0 | 7.8 | 28.4 | 2.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.870 | 25.5 | -2.29 | -12.4 | 15.2 | 0.40 | 39.8 | 24.6 | 8.3 | 12.6 | 2.59 | 0.0 |
| learned mitigator (this phase) | 0.872 | 22.2 | -1.94 | -10.5 | 17.7 | 0.41 | 43.9 | 26.2 | 4.4 | 6.8 | 2.18 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S042.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.912 | 166.9 | -2.85 | -17.8 | 23.3 | 0.43 | 56.3 | 33.0 | 7.8 | 28.4 | 2.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.870 | 33.8 | -2.28 | -12.6 | 15.4 | 0.40 | 40.1 | 24.7 | 7.8 | 12.6 | 2.59 | – |
| learned mitigator (this phase) | 0.872 | 29.5 | -1.95 | -10.7 | 17.8 | 0.41 | 43.9 | 26.2 | 4.4 | 6.8 | 2.17 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.910 | 135.4 | -2.84 | -17.4 | 23.3 | 0.43 | 56.3 | 33.0 | 7.8 | 28.4 | 2.00 | – |
| Butterworth command reducer only | 0.865 | 1.8 | -2.23 | -10.8 | 18.6 | 0.42 | 46.8 | 28.2 | 9.8 | 15.5 | 2.19 | – |
| learned: command history only | 0.742 | 0.2 | -1.70 | -8.6 | 1.6 | 0.46 | 7.7 | 6.1 | 4.4 | 1.9 | 2.44 | – |
| learned: decoder probs only | 0.871 | 0.3 | -1.87 | -7.3 | 24.7 | 0.44 | 55.8 | 31.1 | 3.4 | 5.6 | 2.10 | – |
| learned: probs + command (deployed) | 0.891 | 0.3 | -1.92 | -7.5 | 24.8 | 0.41 | 59.6 | 34.8 | 2.9 | 6.8 | 1.92 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S042.png)
