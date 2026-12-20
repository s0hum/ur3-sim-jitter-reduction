# Sim-in-the-loop jitter mitigation - S101

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.431; probsonly bal. acc 0.448; cmdonly bal. acc 0.441
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.054 | 157.6 | -2.72 | -17.9 | 19.5 | 0.28 | 70.3 | 50.8 | 12.6 | 31.5 | 1.12 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.981 | 30.0 | -2.42 | -12.7 | 10.7 | 0.25 | 42.8 | 32.1 | 8.4 | 8.8 | 1.14 | 0.0 |
| learned mitigator (this phase) | 0.840 | 20.3 | -2.08 | -10.4 | 1.4 | 0.07 | 24.1 | 22.7 | 7.5 | 5.5 | 2.48 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S101.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.057 | 208.9 | -2.71 | -18.1 | 19.5 | 0.28 | 70.3 | 50.8 | 12.6 | 31.5 | 1.12 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.981 | 39.7 | -2.40 | -12.8 | 10.8 | 0.25 | 43.0 | 32.2 | 8.4 | 8.8 | 1.12 | – |
| learned mitigator (this phase) | 0.840 | 26.8 | -2.08 | -10.5 | 1.4 | 0.07 | 24.1 | 22.7 | 7.5 | 5.5 | 2.48 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.054 | 169.5 | -2.71 | -17.8 | 19.5 | 0.28 | 70.3 | 50.8 | 12.6 | 31.5 | 1.12 | – |
| Butterworth command reducer only | 0.980 | 2.2 | -2.88 | -11.8 | 15.6 | 0.29 | 55.4 | 39.7 | 24.3 | 20.0 | 0.92 | – |
| learned: command history only | 1.012 | 0.5 | -2.42 | -8.8 | 12.5 | 0.21 | 58.7 | 46.3 | 14.9 | 12.4 | 0.60 | – |
| learned: decoder probs only | 0.991 | 0.5 | -2.39 | -8.8 | 15.8 | 0.28 | 62.5 | 46.7 | 17.3 | 9.3 | 1.42 | – |
| learned: probs + command (deployed) | 1.017 | 0.5 | -2.40 | -9.8 | 14.9 | 0.24 | 64.6 | 49.7 | 15.4 | 11.9 | 0.58 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S101.png)
