# Sim-in-the-loop jitter mitigation - S019

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.177; probsonly bal. acc 0.183; cmdonly bal. acc 0.191
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.969 | 129.3 | -2.55 | -17.4 | 11.8 | 0.30 | 49.6 | 37.8 | 5.9 | 22.3 | 1.50 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.901 | 28.7 | -2.38 | -13.0 | 9.6 | 0.34 | 38.1 | 28.5 | 9.8 | 7.8 | 0.20 | 0.0 |
| learned mitigator (this phase) | 0.867 | 25.5 | -3.00 | -13.5 | 4.6 | 0.20 | 20.1 | 15.5 | 13.2 | 8.0 | 0.00 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S019.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.972 | 171.4 | -2.74 | -17.8 | 11.8 | 0.30 | 49.6 | 37.8 | 5.9 | 22.3 | 1.50 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.901 | 38.1 | -2.38 | -13.3 | 9.6 | 0.34 | 38.1 | 28.5 | 9.8 | 7.8 | 0.20 | – |
| learned mitigator (this phase) | 0.868 | 33.6 | -3.11 | -13.5 | 4.6 | 0.20 | 20.1 | 15.5 | 13.2 | 8.0 | 0.00 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.970 | 139.1 | -2.55 | -17.3 | 11.8 | 0.30 | 49.6 | 37.8 | 5.9 | 22.3 | 1.50 | – |
| Butterworth command reducer only | 0.897 | 1.1 | -2.18 | -11.0 | 9.3 | 0.32 | 36.9 | 27.6 | 12.7 | 10.7 | 0.48 | – |
| learned: command history only | 0.709 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 1.125 | 4.8 | -2.73 | -7.6 | 13.7 | 0.18 | 63.0 | 49.3 | 10.2 | 6.5 | 0.00 | – |
| learned: probs + command (deployed) | 1.124 | 4.3 | -2.83 | -9.1 | 15.1 | 0.19 | 65.2 | 50.1 | 9.3 | 5.6 | 0.00 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S019.png)
