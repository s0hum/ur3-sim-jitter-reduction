# Sim-in-the-loop jitter mitigation - S085

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.207; probsonly bal. acc 0.213; cmdonly bal. acc 0.250
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.829 | 107.4 | -3.31 | -17.6 | 24.2 | 0.48 | 44.2 | 20.0 | 10.2 | 19.6 | 1.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.783 | 23.6 | -2.51 | -11.7 | 20.1 | 0.47 | 35.2 | 15.1 | 11.7 | 9.2 | 2.66 | 0.0 |
| learned mitigator (this phase) | 0.964 | 36.5 | -2.54 | -15.1 | 29.9 | 0.39 | 79.8 | 49.8 | 20.5 | 22.5 | 1.06 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S085.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.831 | 142.4 | -3.42 | -18.1 | 24.2 | 0.48 | 44.2 | 20.0 | 10.2 | 19.6 | 1.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.783 | 31.2 | -2.50 | -11.9 | 20.2 | 0.47 | 35.4 | 15.2 | 11.2 | 9.2 | 2.63 | – |
| learned mitigator (this phase) | 0.964 | 48.0 | -2.54 | -15.4 | 30.0 | 0.39 | 79.8 | 49.8 | 20.5 | 22.5 | 1.06 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.829 | 115.6 | -3.32 | -17.6 | 24.2 | 0.48 | 44.2 | 20.0 | 10.2 | 19.6 | 1.75 | – |
| Butterworth command reducer only | 0.791 | 1.5 | -2.25 | -10.2 | 22.7 | 0.49 | 39.2 | 16.5 | 10.2 | 12.6 | 2.13 | – |
| learned: command history only | 1.103 | 8.8 | -2.64 | -10.8 | 31.8 | 0.33 | 94.4 | 62.6 | 21.0 | 29.3 | 1.68 | – |
| learned: decoder probs only | 1.038 | 6.8 | -2.54 | -11.5 | 40.8 | 0.42 | 97.8 | 57.0 | 19.0 | 17.0 | 2.03 | – |
| learned: probs + command (deployed) | 1.048 | 8.6 | -2.60 | -11.8 | 37.2 | 0.39 | 95.2 | 58.1 | 21.5 | 24.7 | 1.01 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S085.png)
