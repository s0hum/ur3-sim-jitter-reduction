# Sim-in-the-loop jitter mitigation - S025

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.335; probsonly bal. acc 0.314; cmdonly bal. acc 0.345
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.000 | 125.0 | -2.62 | -17.5 | 12.1 | 0.18 | 64.0 | 51.8 | 9.8 | 23.5 | 2.44 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.919 | 17.9 | -2.14 | -11.9 | 6.2 | 0.15 | 40.2 | 34.1 | 5.9 | 8.7 | 1.37 | 0.0 |
| learned mitigator (this phase) | 0.866 | 16.9 | -1.90 | -10.1 | 4.8 | 0.15 | 33.0 | 28.2 | 6.8 | 7.8 | 1.31 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S025.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.002 | 165.8 | -2.70 | -18.0 | 12.1 | 0.18 | 64.0 | 51.8 | 9.8 | 23.5 | 2.44 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.919 | 23.7 | -2.14 | -12.1 | 6.3 | 0.15 | 40.6 | 34.3 | 5.9 | 8.7 | 1.35 | – |
| learned mitigator (this phase) | 0.866 | 22.4 | -1.90 | -10.1 | 4.8 | 0.15 | 32.9 | 28.2 | 6.8 | 7.8 | 1.30 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.000 | 134.5 | -2.63 | -17.5 | 12.1 | 0.18 | 63.9 | 51.8 | 9.8 | 23.5 | 2.44 | – |
| Butterworth command reducer only | 0.963 | 3.0 | -2.22 | -12.3 | 10.4 | 0.18 | 56.9 | 46.5 | 14.6 | 19.9 | 2.66 | – |
| learned: command history only | 0.896 | 0.4 | -2.01 | -8.9 | 6.4 | 0.16 | 39.3 | 32.9 | 6.8 | 9.7 | 1.76 | – |
| learned: decoder probs only | 0.907 | 0.4 | -2.13 | -8.2 | 15.1 | 0.33 | 47.1 | 32.0 | 8.8 | 10.2 | 2.00 | – |
| learned: probs + command (deployed) | 0.962 | 0.4 | -2.13 | -8.3 | 13.5 | 0.25 | 55.1 | 41.6 | 8.8 | 11.2 | 2.52 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S025.png)
