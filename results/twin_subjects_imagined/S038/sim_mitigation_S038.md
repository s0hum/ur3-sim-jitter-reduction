# Sim-in-the-loop jitter mitigation - S038

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.337; probsonly bal. acc 0.314; cmdonly bal. acc 0.302
- output: hard, threshold 0.6, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.940 | 108.6 | -3.11 | -17.3 | 4.1 | 0.17 | 41.4 | 37.3 | 11.7 | 14.8 | 1.24 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.880 | 25.8 | -2.05 | -13.1 | 1.4 | 0.10 | 27.1 | 25.7 | 5.4 | 5.3 | 3.11 | 0.0 |
| learned mitigator (this phase) | 0.730 | 5.0 | -1.61 | -8.5 | 0.0 | 0.00 | 1.0 | 1.0 | 1.0 | 0.0 | – | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S038.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.942 | 143.9 | -3.19 | -17.8 | 4.1 | 0.17 | 41.4 | 37.3 | 11.7 | 14.8 | 1.24 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.881 | 34.2 | -2.04 | -13.3 | 1.4 | 0.10 | 27.2 | 25.8 | 5.4 | 5.3 | 3.09 | – |
| learned mitigator (this phase) | 0.730 | 6.6 | -1.61 | -8.6 | 0.0 | 0.00 | 1.0 | 1.0 | 1.0 | 0.0 | – | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.940 | 116.8 | -3.11 | -17.3 | 4.1 | 0.17 | 41.4 | 37.3 | 11.7 | 14.8 | 1.24 | – |
| Butterworth command reducer only | 0.911 | 2.6 | -2.29 | -11.7 | 3.8 | 0.17 | 37.6 | 33.8 | 15.6 | 12.4 | 1.58 | – |
| learned: command history only | 0.709 | 0.1 | -1.92 | -9.0 | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.726 | 0.1 | -2.27 | -8.2 | 0.0 | 0.00 | 3.4 | 3.4 | 1.5 | 0.0 | – | – |
| learned: probs + command (deployed) | 0.761 | 0.2 | -1.78 | -8.1 | 0.0 | 0.00 | 4.8 | 4.8 | 3.4 | 0.0 | – | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S038.png)
