# Sim-in-the-loop jitter mitigation - S079

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.342; probsonly bal. acc 0.309; cmdonly bal. acc 0.299
- output: soft, low-pass 0.70 Hz (0.35 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.844 | 99.6 | -2.59 | -17.2 | 17.3 | 0.32 | 45.2 | 27.9 | 7.5 | 16.0 | 1.43 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.790 | 20.7 | -2.23 | -10.2 | 14.3 | 0.29 | 34.9 | 20.7 | 8.4 | 9.5 | 2.25 | 0.0 |
| learned mitigator (this phase) | 0.657 | 11.0 | -2.10 | -8.6 | 24.0 | 0.78 | 30.6 | 6.6 | 6.1 | 4.8 | 1.20 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S079.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.845 | 132.0 | -2.79 | -18.0 | 17.3 | 0.32 | 45.2 | 27.9 | 7.5 | 16.0 | 1.43 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.790 | 27.5 | -2.24 | -10.3 | 14.3 | 0.29 | 34.9 | 20.6 | 8.4 | 9.5 | 2.25 | – |
| learned mitigator (this phase) | 0.657 | 14.6 | -2.10 | -8.7 | 24.0 | 0.77 | 30.6 | 6.6 | 6.1 | 4.8 | 1.20 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.844 | 107.1 | -2.59 | -17.2 | 17.3 | 0.32 | 45.2 | 27.9 | 7.5 | 16.0 | 1.43 | – |
| Butterworth command reducer only | 0.793 | 0.8 | -2.08 | -9.2 | 16.7 | 0.31 | 41.8 | 25.0 | 7.9 | 12.4 | 1.73 | – |
| learned: command history only | 0.695 | 0.3 | -2.12 | 0.2 | 6.8 | 0.50 | 10.4 | 3.6 | 2.3 | 1.4 | 2.57 | – |
| learned: decoder probs only | 0.668 | 0.4 | -2.11 | -6.6 | 22.3 | 0.74 | 27.2 | 4.9 | 5.1 | 2.6 | 1.32 | – |
| learned: probs + command (deployed) | 0.673 | 0.4 | -2.14 | -6.7 | 26.1 | 0.72 | 35.1 | 8.9 | 7.5 | 6.0 | 1.15 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S079.png)
