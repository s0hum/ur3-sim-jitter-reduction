# Sim-in-the-loop jitter mitigation - S018

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.413; probsonly bal. acc 0.440; cmdonly bal. acc 0.325
- output: hard, threshold 0.4, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.940 | 141.8 | -3.21 | -17.5 | 26.5 | 0.47 | 57.1 | 30.6 | 11.2 | 32.0 | 0.56 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.840 | 27.2 | -2.69 | -13.4 | 24.7 | 0.57 | 43.4 | 18.7 | 14.6 | 16.7 | 0.88 | 0.0 |
| learned mitigator (this phase) | 0.817 | 22.7 | -2.27 | -11.8 | 28.0 | 0.52 | 49.3 | 21.3 | 8.8 | 8.0 | 0.94 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S018.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.943 | 188.0 | -3.32 | -18.0 | 26.5 | 0.47 | 57.1 | 30.6 | 11.2 | 32.0 | 0.56 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.841 | 36.0 | -2.69 | -13.6 | 24.9 | 0.57 | 43.7 | 18.9 | 14.6 | 16.7 | 0.86 | – |
| learned mitigator (this phase) | 0.817 | 30.1 | -2.28 | -12.0 | 28.0 | 0.52 | 49.2 | 21.2 | 8.8 | 8.0 | 0.94 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.941 | 152.6 | -3.21 | -17.4 | 26.5 | 0.47 | 57.1 | 30.6 | 11.2 | 32.0 | 0.56 | – |
| Butterworth command reducer only | 0.883 | 3.5 | -3.03 | -12.2 | 23.9 | 0.51 | 48.0 | 24.1 | 18.5 | 25.9 | 0.75 | – |
| learned: command history only | 0.778 | 0.7 | -2.04 | -9.0 | 15.1 | 0.56 | 26.4 | 11.2 | 9.8 | 6.8 | 1.48 | – |
| learned: decoder probs only | 0.862 | 0.7 | -2.14 | -8.7 | 35.0 | 0.49 | 62.2 | 27.2 | 8.8 | 7.0 | 1.11 | – |
| learned: probs + command (deployed) | 0.847 | 0.8 | -2.08 | -9.0 | 34.8 | 0.49 | 63.1 | 28.4 | 9.8 | 8.7 | 1.03 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S018.png)
