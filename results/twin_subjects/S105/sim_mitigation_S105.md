# Sim-in-the-loop jitter mitigation - S105

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.604; probsonly bal. acc 0.621; cmdonly bal. acc 0.458
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.695 | 97.0 | -2.48 | -17.4 | 46.7 | 0.79 | 59.6 | 12.9 | 3.9 | 15.3 | 1.88 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.691 | 19.0 | -2.05 | -11.3 | 39.2 | 0.79 | 49.9 | 10.7 | 3.9 | 11.4 | 2.26 | 0.0 |
| learned mitigator (this phase) | 0.589 | 20.9 | -1.85 | -9.3 | 41.9 | 0.92 | 44.7 | 2.8 | 2.0 | 5.1 | 1.87 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S105.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.697 | 128.6 | -2.46 | -17.8 | 46.7 | 0.79 | 59.6 | 12.9 | 3.9 | 15.3 | 1.88 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.690 | 25.2 | -2.05 | -11.5 | 39.5 | 0.79 | 50.3 | 10.8 | 2.9 | 11.4 | 2.25 | – |
| learned mitigator (this phase) | 0.589 | 27.7 | -1.85 | -9.4 | 42.0 | 0.92 | 44.8 | 2.9 | 2.0 | 5.1 | 1.87 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.695 | 104.4 | -2.48 | -17.5 | 46.7 | 0.79 | 59.6 | 12.8 | 3.9 | 15.3 | 1.88 | – |
| Butterworth command reducer only | 0.690 | 1.4 | -2.05 | -9.8 | 40.6 | 0.79 | 51.8 | 11.2 | 3.4 | 12.1 | 2.33 | – |
| learned: command history only | 0.686 | 0.2 | -1.79 | -6.0 | 22.2 | 0.85 | 27.1 | 4.9 | 2.0 | 6.8 | 2.95 | – |
| learned: decoder probs only | 0.623 | 0.2 | -1.80 | -6.2 | 47.6 | 0.89 | 52.4 | 4.8 | 2.0 | 5.8 | 1.96 | – |
| learned: probs + command (deployed) | 0.601 | 0.2 | -1.82 | -6.1 | 48.7 | 0.93 | 51.5 | 2.8 | 2.4 | 6.1 | 1.85 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S105.png)
