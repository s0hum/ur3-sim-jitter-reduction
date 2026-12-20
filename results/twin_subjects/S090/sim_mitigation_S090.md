# Sim-in-the-loop jitter mitigation - S090

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.164; probsonly bal. acc 0.173; cmdonly bal. acc 0.191
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.051 | 138.6 | -3.10 | -17.6 | 14.4 | 0.20 | 62.9 | 48.5 | 12.7 | 26.7 | 1.88 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.953 | 26.3 | -2.15 | -12.8 | 13.5 | 0.25 | 44.3 | 30.8 | 9.8 | 9.7 | 0.24 | 0.0 |
| learned mitigator (this phase) | 0.734 | 2.4 | -2.22 | -12.9 | 1.0 | 0.21 | 4.7 | 3.7 | 1.5 | 0.2 | 0.62 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S090.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.054 | 183.7 | -3.13 | -17.9 | 14.4 | 0.20 | 62.9 | 48.5 | 12.7 | 26.7 | 1.88 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.953 | 34.8 | -2.14 | -12.9 | 13.5 | 0.25 | 44.5 | 31.0 | 9.3 | 9.7 | 0.24 | – |
| learned mitigator (this phase) | 0.734 | 2.9 | -2.22 | -13.1 | 1.0 | 0.21 | 4.7 | 3.7 | 1.5 | 0.2 | 0.62 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.052 | 149.1 | -3.10 | -17.5 | 14.4 | 0.20 | 62.9 | 48.5 | 12.7 | 26.7 | 1.88 | – |
| Butterworth command reducer only | 0.988 | 1.9 | -2.68 | -11.5 | 12.3 | 0.20 | 52.4 | 40.1 | 15.6 | 16.7 | 0.06 | – |
| learned: command history only | 0.709 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.727 | 1.6 | -1.58 | -12.7 | 0.9 | 0.31 | 2.8 | 1.9 | 2.0 | 0.5 | 0.12 | – |
| learned: probs + command (deployed) | 0.732 | 2.1 | -1.64 | -12.7 | 1.3 | 0.29 | 4.3 | 3.1 | 2.9 | 1.5 | 0.60 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S090.png)
