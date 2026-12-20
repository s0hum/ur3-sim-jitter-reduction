# Sim-in-the-loop jitter mitigation - S012

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.386; probsonly bal. acc 0.412; cmdonly bal. acc 0.386
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.936 | 111.2 | -2.59 | -17.2 | 25.8 | 0.41 | 61.1 | 35.3 | 5.9 | 17.9 | 2.12 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.873 | 31.4 | -2.37 | -12.3 | 21.9 | 0.44 | 47.6 | 25.7 | 10.2 | 10.9 | 1.46 | 0.0 |
| learned mitigator (this phase) | 0.820 | 27.5 | -2.66 | -11.6 | 18.6 | 0.49 | 38.0 | 19.5 | 8.8 | 8.7 | 2.26 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S012.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.938 | 147.5 | -2.65 | -17.7 | 25.8 | 0.41 | 61.1 | 35.3 | 5.9 | 17.9 | 2.12 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.873 | 41.6 | -2.38 | -12.6 | 22.0 | 0.44 | 47.8 | 25.7 | 10.2 | 10.9 | 1.44 | – |
| learned mitigator (this phase) | 0.820 | 36.4 | -2.66 | -11.9 | 18.6 | 0.49 | 38.1 | 19.5 | 8.8 | 8.7 | 2.26 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.936 | 119.7 | -2.58 | -17.1 | 25.8 | 0.41 | 61.1 | 35.3 | 5.9 | 17.9 | 2.12 | – |
| Butterworth command reducer only | 0.895 | 1.6 | -2.32 | -11.0 | 24.3 | 0.42 | 54.3 | 30.0 | 13.7 | 14.8 | 1.06 | – |
| learned: command history only | 0.806 | 0.3 | -2.23 | -8.3 | 19.9 | 0.46 | 43.5 | 23.6 | 10.7 | 9.9 | 1.50 | – |
| learned: decoder probs only | 0.747 | 0.3 | -1.68 | -8.0 | 11.1 | 0.49 | 28.2 | 17.0 | 3.4 | 4.6 | 2.81 | – |
| learned: probs + command (deployed) | 0.853 | 0.3 | -2.28 | -8.1 | 19.1 | 0.49 | 45.9 | 26.8 | 9.8 | 8.7 | 2.17 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S012.png)
