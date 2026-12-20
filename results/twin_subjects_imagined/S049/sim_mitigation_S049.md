# Sim-in-the-loop jitter mitigation - S049

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.355; probsonly bal. acc 0.375; cmdonly bal. acc 0.375
- output: soft, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.813 | 93.8 | -2.54 | -17.6 | 14.8 | 0.39 | 31.8 | 17.0 | 4.4 | 13.3 | 2.01 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.785 | 22.7 | -2.08 | -12.2 | 11.2 | 0.41 | 22.5 | 11.4 | 6.3 | 7.8 | 2.31 | 0.0 |
| learned mitigator (this phase) | 0.747 | 11.6 | -2.01 | -10.1 | 16.5 | 0.43 | 34.8 | 18.2 | 3.4 | 5.1 | 1.68 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S049.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.814 | 124.4 | -2.74 | -18.0 | 14.8 | 0.39 | 31.8 | 17.0 | 4.4 | 13.3 | 2.01 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.785 | 30.1 | -2.08 | -12.4 | 11.3 | 0.41 | 22.8 | 11.5 | 6.3 | 7.8 | 2.29 | – |
| learned mitigator (this phase) | 0.747 | 15.4 | -2.01 | -10.2 | 16.5 | 0.43 | 34.8 | 18.3 | 3.4 | 5.1 | 1.68 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.813 | 100.9 | -2.54 | -17.6 | 14.8 | 0.39 | 31.8 | 16.9 | 4.4 | 13.3 | 2.01 | – |
| Butterworth command reducer only | 0.786 | 1.3 | -2.03 | -10.7 | 13.2 | 0.41 | 26.5 | 13.3 | 5.9 | 9.7 | 2.26 | – |
| learned: command history only | 0.728 | 0.2 | -2.29 | 5.1 | 3.6 | 0.44 | 8.8 | 5.1 | 3.4 | 0.7 | 2.40 | – |
| learned: decoder probs only | 0.779 | 0.3 | -2.04 | -8.6 | 18.3 | 0.44 | 45.2 | 26.9 | 4.9 | 6.1 | 1.76 | – |
| learned: probs + command (deployed) | 0.787 | 0.3 | -2.00 | -8.7 | 17.1 | 0.42 | 45.8 | 28.7 | 6.3 | 5.1 | 1.68 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S049.png)
