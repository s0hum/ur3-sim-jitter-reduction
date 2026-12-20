# Sim-in-the-loop jitter mitigation - S034

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.313; probsonly bal. acc 0.341; cmdonly bal. acc 0.205
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.915 | 117.9 | -2.92 | -17.1 | 34.4 | 0.50 | 67.7 | 33.3 | 10.2 | 26.2 | 1.63 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.858 | 32.0 | -2.53 | -13.2 | 25.5 | 0.51 | 50.5 | 25.0 | 15.1 | 14.8 | 2.19 | 0.0 |
| learned mitigator (this phase) | 0.795 | 19.9 | -2.56 | -14.0 | 39.8 | 0.63 | 63.4 | 23.6 | 10.7 | 16.0 | 0.88 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S034.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.917 | 156.2 | -2.95 | -17.8 | 34.4 | 0.50 | 67.7 | 33.3 | 10.2 | 26.2 | 1.63 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.858 | 42.4 | -2.53 | -13.6 | 25.7 | 0.51 | 50.7 | 25.0 | 15.1 | 14.8 | 2.17 | – |
| learned mitigator (this phase) | 0.795 | 25.8 | -2.57 | -14.1 | 39.9 | 0.63 | 63.6 | 23.7 | 10.7 | 16.0 | 0.88 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.915 | 126.8 | -2.92 | -17.1 | 34.4 | 0.50 | 67.7 | 33.3 | 10.2 | 26.2 | 1.63 | – |
| Butterworth command reducer only | 0.884 | 1.6 | -2.30 | -10.1 | 30.7 | 0.49 | 62.2 | 31.5 | 11.7 | 16.2 | 2.22 | – |
| learned: command history only | 1.023 | 6.8 | -2.54 | -11.5 | 42.9 | 0.46 | 91.5 | 48.6 | 15.1 | 22.5 | 1.11 | – |
| learned: decoder probs only | 0.782 | 5.5 | -2.24 | -12.3 | 38.2 | 0.63 | 60.7 | 22.5 | 7.8 | 11.9 | 1.22 | – |
| learned: probs + command (deployed) | 0.820 | 7.1 | -2.51 | -13.3 | 38.5 | 0.59 | 65.9 | 27.5 | 11.2 | 18.2 | 1.25 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S034.png)
