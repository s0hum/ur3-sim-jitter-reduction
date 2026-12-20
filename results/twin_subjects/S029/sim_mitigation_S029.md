# Sim-in-the-loop jitter mitigation - S029

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.551; probsonly bal. acc 0.563; cmdonly bal. acc 0.400
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.783 | 90.6 | -2.73 | -17.2 | 28.6 | 0.63 | 41.5 | 13.0 | 4.7 | 12.5 | 2.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.774 | 25.5 | -2.01 | -11.1 | 23.7 | 0.61 | 34.3 | 10.7 | 7.6 | 9.1 | 2.46 | 0.0 |
| learned mitigator (this phase) | 0.709 | 7.0 | -2.13 | -7.7 | 22.5 | 0.67 | 29.2 | 6.7 | 2.8 | 4.3 | 1.43 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S029.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.784 | 120.1 | -2.79 | -17.6 | 28.6 | 0.63 | 41.5 | 13.0 | 4.7 | 12.5 | 2.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.774 | 33.8 | -2.01 | -11.3 | 23.9 | 0.61 | 34.7 | 10.8 | 7.1 | 9.1 | 2.45 | – |
| learned mitigator (this phase) | 0.709 | 9.3 | -2.13 | -7.7 | 22.5 | 0.67 | 29.2 | 6.7 | 2.8 | 4.3 | 1.43 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.783 | 97.4 | -2.73 | -17.2 | 28.6 | 0.63 | 41.5 | 13.0 | 4.7 | 12.5 | 2.00 | – |
| Butterworth command reducer only | 0.769 | 1.3 | -1.97 | -9.9 | 24.5 | 0.61 | 35.2 | 10.8 | 7.1 | 9.4 | 2.32 | – |
| learned: command history only | 0.702 | 0.1 | -2.04 | -3.0 | 6.6 | 0.41 | 9.4 | 2.9 | 2.4 | 3.1 | 3.38 | – |
| learned: decoder probs only | 0.702 | 0.1 | -2.12 | -6.5 | 22.6 | 0.71 | 27.2 | 4.6 | 2.4 | 3.8 | 2.16 | – |
| learned: probs + command (deployed) | 0.713 | 0.2 | -2.10 | -6.5 | 22.7 | 0.62 | 29.8 | 7.1 | 2.8 | 3.8 | 2.12 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S029.png)
