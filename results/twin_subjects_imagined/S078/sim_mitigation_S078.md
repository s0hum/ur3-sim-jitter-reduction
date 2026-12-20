# Sim-in-the-loop jitter mitigation - S078

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.176; probsonly bal. acc 0.185; cmdonly bal. acc 0.198
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.107 | 164.7 | -2.65 | -17.5 | 23.2 | 0.30 | 78.2 | 55.0 | 9.3 | 39.5 | 0.56 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 1.032 | 28.4 | -2.44 | -11.1 | 13.6 | 0.28 | 50.8 | 37.2 | 10.7 | 10.4 | 0.74 | 0.0 |
| learned mitigator (this phase) | 0.723 | 11.3 | -2.46 | -13.4 | 1.1 | 0.27 | 3.4 | 2.3 | 1.5 | 0.5 | 0.76 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S078.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.110 | 218.3 | -2.70 | -17.9 | 23.2 | 0.30 | 78.2 | 55.0 | 9.3 | 39.5 | 0.56 | – |
| Butterworth reducer + decision filter (Phase 5) | 1.033 | 37.7 | -2.45 | -11.2 | 13.6 | 0.28 | 50.8 | 37.2 | 10.2 | 10.4 | 0.74 | – |
| learned mitigator (this phase) | 0.723 | 14.9 | -2.48 | -13.5 | 1.1 | 0.27 | 3.4 | 2.3 | 1.5 | 0.5 | 0.76 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.108 | 177.2 | -2.65 | -17.3 | 23.2 | 0.30 | 78.2 | 55.0 | 9.3 | 39.5 | 0.56 | – |
| Butterworth command reducer only | 0.979 | 0.5 | -2.36 | -9.7 | 20.2 | 0.32 | 61.7 | 41.4 | 14.1 | 15.5 | 0.89 | – |
| learned: command history only | 0.711 | 2.2 | -1.49 | -12.8 | 0.3 | 0.35 | 0.5 | 0.2 | 2.9 | 0.0 | 1.67 | – |
| learned: decoder probs only | 1.215 | 7.2 | -2.58 | -5.4 | 20.4 | 0.21 | 96.6 | 76.2 | 7.3 | 20.8 | 0.21 | – |
| learned: probs + command (deployed) | 0.724 | 2.2 | -1.54 | -12.5 | 0.5 | 0.36 | 2.1 | 1.6 | 1.5 | 0.0 | 1.63 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S078.png)
