# Sim-in-the-loop jitter mitigation - S038

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.295; probsonly bal. acc 0.314; cmdonly bal. acc 0.330
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.987 | 133.8 | -3.50 | -17.3 | 23.2 | 0.32 | 60.7 | 37.4 | 11.2 | 25.0 | 1.13 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.966 | 37.5 | -2.64 | -15.2 | 19.6 | 0.30 | 55.1 | 35.4 | 19.5 | 17.7 | 1.19 | 0.0 |
| learned mitigator (this phase) | 0.880 | 28.1 | -2.48 | -11.6 | 6.6 | 0.19 | 33.5 | 26.9 | 7.8 | 7.5 | 1.39 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S038.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.990 | 177.4 | -3.71 | -17.9 | 23.2 | 0.32 | 60.7 | 37.4 | 11.2 | 25.0 | 1.13 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.967 | 49.7 | -2.65 | -15.6 | 19.7 | 0.30 | 55.2 | 35.5 | 19.5 | 17.7 | 1.18 | – |
| learned mitigator (this phase) | 0.880 | 37.3 | -2.53 | -11.6 | 6.6 | 0.19 | 33.6 | 26.9 | 7.8 | 7.5 | 1.39 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.988 | 143.9 | -3.50 | -17.2 | 23.3 | 0.32 | 60.7 | 37.4 | 11.2 | 25.0 | 1.13 | – |
| Butterworth command reducer only | 0.953 | 3.2 | -2.58 | -12.8 | 20.2 | 0.31 | 55.2 | 35.0 | 19.5 | 16.7 | 1.30 | – |
| learned: command history only | 0.805 | 0.2 | -1.78 | -8.1 | 8.6 | 0.28 | 25.4 | 16.8 | 7.3 | 5.3 | 2.33 | – |
| learned: decoder probs only | 1.077 | 0.4 | -2.17 | -5.4 | 16.5 | 0.21 | 69.1 | 52.6 | 7.3 | 5.6 | 0.36 | – |
| learned: probs + command (deployed) | 1.078 | 0.4 | -2.37 | -4.9 | 16.6 | 0.22 | 65.6 | 49.0 | 7.8 | 5.8 | 0.62 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S038.png)
