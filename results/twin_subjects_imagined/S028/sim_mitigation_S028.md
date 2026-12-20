# Sim-in-the-loop jitter mitigation - S028

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.343; probsonly bal. acc 0.338; cmdonly bal. acc 0.311
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.953 | 122.8 | -3.13 | -17.6 | 18.5 | 0.36 | 47.9 | 29.4 | 16.6 | 23.5 | 1.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.914 | 20.9 | -1.93 | -11.3 | 10.0 | 0.28 | 33.8 | 23.8 | 6.3 | 8.0 | 1.95 | 0.0 |
| learned mitigator (this phase) | 0.758 | 12.8 | -1.87 | -10.3 | 11.2 | 0.39 | 19.9 | 8.7 | 5.4 | 3.4 | 0.44 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S028.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.956 | 162.8 | -3.24 | -18.1 | 18.5 | 0.36 | 47.9 | 29.4 | 16.6 | 23.5 | 1.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.914 | 27.7 | -1.93 | -11.4 | 10.1 | 0.28 | 34.0 | 24.0 | 5.9 | 8.0 | 1.94 | – |
| learned mitigator (this phase) | 0.758 | 16.9 | -1.87 | -10.5 | 11.3 | 0.39 | 19.9 | 8.7 | 5.4 | 3.4 | 0.44 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.954 | 132.1 | -3.13 | -17.6 | 18.5 | 0.36 | 47.8 | 29.3 | 16.6 | 23.5 | 1.00 | – |
| Butterworth command reducer only | 0.900 | 1.7 | -2.90 | -10.9 | 15.9 | 0.34 | 41.2 | 25.3 | 15.1 | 14.1 | 1.61 | – |
| learned: command history only | 0.832 | 0.4 | -1.97 | -9.1 | 11.3 | 0.37 | 27.1 | 15.7 | 8.3 | 5.8 | 1.44 | – |
| learned: decoder probs only | 0.846 | 0.2 | -1.86 | -8.4 | 13.7 | 0.27 | 30.6 | 16.9 | 3.9 | 3.4 | 0.40 | – |
| learned: probs + command (deployed) | 0.827 | 0.3 | -2.03 | -8.9 | 14.8 | 0.32 | 30.3 | 15.5 | 6.3 | 4.6 | 2.11 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S028.png)
