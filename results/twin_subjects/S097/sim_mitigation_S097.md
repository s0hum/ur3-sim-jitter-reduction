# Sim-in-the-loop jitter mitigation - S097

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.265; probsonly bal. acc 0.283; cmdonly bal. acc 0.249
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.081 | 169.7 | -2.77 | -17.5 | 27.8 | 0.34 | 84.2 | 56.4 | 17.6 | 48.7 | 0.62 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 1.020 | 26.9 | -2.42 | -12.8 | 31.2 | 0.38 | 82.4 | 51.2 | 17.1 | 21.8 | 0.51 | 0.0 |
| learned mitigator (this phase) | 0.882 | 18.8 | -2.22 | -10.9 | 6.3 | 0.21 | 37.2 | 30.8 | 11.2 | 9.0 | 0.00 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S097.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.085 | 225.1 | -2.73 | -18.1 | 27.8 | 0.34 | 84.2 | 56.4 | 17.6 | 48.7 | 0.62 | – |
| Butterworth reducer + decision filter (Phase 5) | 1.020 | 35.7 | -2.42 | -13.0 | 31.2 | 0.38 | 82.7 | 51.5 | 14.6 | 21.8 | 0.49 | – |
| learned mitigator (this phase) | 0.882 | 24.9 | -2.22 | -11.0 | 6.3 | 0.21 | 37.2 | 30.9 | 11.2 | 9.0 | 0.00 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.082 | 182.6 | -2.76 | -17.4 | 27.8 | 0.34 | 84.2 | 56.4 | 17.6 | 48.7 | 0.62 | – |
| Butterworth command reducer only | 0.997 | 2.4 | -2.52 | -11.3 | 25.0 | 0.34 | 74.5 | 49.5 | 20.5 | 27.1 | 0.09 | – |
| learned: command history only | 0.951 | 0.5 | -2.14 | -8.4 | 11.5 | 0.23 | 53.1 | 41.6 | 13.2 | 13.1 | 0.57 | – |
| learned: decoder probs only | 1.052 | 0.4 | -2.34 | -7.2 | 6.5 | 0.10 | 67.5 | 61.0 | 11.7 | 9.0 | 0.55 | – |
| learned: probs + command (deployed) | 1.007 | 0.5 | -2.24 | -8.2 | 10.5 | 0.15 | 67.5 | 57.0 | 13.7 | 12.4 | 0.41 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S097.png)
