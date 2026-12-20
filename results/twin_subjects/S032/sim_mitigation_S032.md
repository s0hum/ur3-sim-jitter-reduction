# Sim-in-the-loop jitter mitigation - S032

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.584; probsonly bal. acc 0.591; cmdonly bal. acc 0.573
- output: soft, low-pass 1.50 Hz (0.75 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.720 | 96.7 | -2.56 | -17.3 | 47.5 | 0.80 | 59.0 | 11.6 | 2.8 | 13.6 | 1.63 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.712 | 16.8 | -2.01 | -11.2 | 35.6 | 0.81 | 43.7 | 8.0 | 4.2 | 9.5 | 2.09 | 0.0 |
| learned mitigator (this phase) | 0.643 | 7.3 | -2.00 | -11.1 | 33.5 | 0.87 | 38.0 | 4.5 | 3.7 | 7.4 | 2.06 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S032.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.721 | 128.3 | -2.57 | -17.6 | 47.5 | 0.80 | 59.0 | 11.6 | 2.8 | 13.6 | 1.63 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.711 | 22.3 | -2.01 | -11.3 | 36.0 | 0.81 | 44.1 | 8.2 | 4.2 | 9.5 | 2.07 | – |
| learned mitigator (this phase) | 0.642 | 9.5 | -2.00 | -11.2 | 33.5 | 0.87 | 38.0 | 4.5 | 3.7 | 7.4 | 2.06 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.720 | 104.1 | -2.56 | -17.3 | 47.5 | 0.80 | 59.0 | 11.6 | 2.8 | 13.6 | 1.63 | – |
| Butterworth command reducer only | 0.711 | 1.4 | -2.08 | -9.8 | 41.7 | 0.83 | 50.4 | 8.7 | 4.2 | 10.5 | 2.07 | – |
| learned: command history only | 0.653 | 1.1 | -2.04 | -9.8 | 37.7 | 0.89 | 42.5 | 4.8 | 6.1 | 8.8 | 2.17 | – |
| learned: decoder probs only | 0.633 | 1.1 | -2.00 | -9.7 | 36.5 | 0.89 | 41.1 | 4.5 | 3.3 | 7.6 | 1.97 | – |
| learned: probs + command (deployed) | 0.627 | 1.1 | -1.96 | -9.7 | 39.0 | 0.91 | 43.3 | 4.2 | 3.3 | 7.2 | 1.98 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S032.png)
