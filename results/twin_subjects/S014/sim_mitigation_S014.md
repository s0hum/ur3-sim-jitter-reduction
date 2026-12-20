# Sim-in-the-loop jitter mitigation - S014

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.507; probsonly bal. acc 0.523; cmdonly bal. acc 0.360
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.795 | 88.3 | -3.06 | -inf | 31.8 | 0.66 | 44.9 | 13.1 | 7.8 | 10.9 | 1.62 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.777 | 16.6 | -2.37 | -11.7 | 27.9 | 0.69 | 38.7 | 10.8 | 5.9 | 8.0 | 1.99 | 0.0 |
| learned mitigator (this phase) | 0.742 | 15.4 | -1.92 | -9.1 | 22.8 | 0.65 | 30.8 | 8.0 | 4.9 | 4.4 | 2.52 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S014.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.796 | 117.1 | -3.20 | -17.9 | 31.8 | 0.66 | 44.9 | 13.1 | 7.8 | 10.9 | 1.62 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.777 | 21.9 | -2.37 | -11.8 | 28.2 | 0.69 | 39.1 | 10.9 | 6.3 | 8.0 | 1.97 | – |
| learned mitigator (this phase) | 0.742 | 20.5 | -1.93 | -9.2 | 22.8 | 0.65 | 30.8 | 8.0 | 4.9 | 4.4 | 2.52 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.795 | 95.0 | -3.06 | -inf | 31.8 | 0.66 | 44.9 | 13.1 | 7.8 | 10.9 | 1.62 | – |
| Butterworth command reducer only | 0.786 | 2.1 | -2.37 | -10.9 | 28.8 | 0.65 | 41.3 | 12.6 | 9.3 | 9.2 | 1.86 | – |
| learned: command history only | 0.732 | 0.2 | -1.70 | -7.8 | 12.7 | 0.45 | 15.7 | 3.0 | 0.0 | 2.7 | 2.58 | – |
| learned: decoder probs only | 0.790 | 0.3 | -1.86 | -7.5 | 38.2 | 0.63 | 55.0 | 16.8 | 4.4 | 4.6 | 0.90 | – |
| learned: probs + command (deployed) | 0.719 | 0.3 | -1.80 | -7.9 | 29.9 | 0.86 | 34.9 | 5.1 | 3.4 | 4.6 | 1.94 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S014.png)
