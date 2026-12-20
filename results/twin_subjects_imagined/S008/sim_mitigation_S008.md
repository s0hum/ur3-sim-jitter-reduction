# Sim-in-the-loop jitter mitigation - S008

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.285; probsonly bal. acc 0.287; cmdonly bal. acc 0.331
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.847 | 99.8 | -2.82 | -17.4 | 23.2 | 0.50 | 38.4 | 15.2 | 13.7 | 14.3 | 1.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.826 | 20.8 | -1.97 | -11.2 | 15.4 | 0.42 | 29.3 | 13.9 | 7.3 | 4.8 | 0.97 | 0.0 |
| learned mitigator (this phase) | 0.835 | 20.0 | -2.29 | -9.3 | 22.8 | 0.56 | 37.9 | 15.2 | 8.8 | 7.5 | 1.79 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S008.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.849 | 132.4 | -3.21 | -18.2 | 23.2 | 0.50 | 38.4 | 15.2 | 13.7 | 14.3 | 1.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.826 | 27.5 | -1.97 | -11.4 | 15.4 | 0.42 | 29.3 | 13.9 | 7.3 | 4.8 | 0.97 | – |
| learned mitigator (this phase) | 0.835 | 26.5 | -2.29 | -9.5 | 22.7 | 0.56 | 37.9 | 15.2 | 8.8 | 7.5 | 1.79 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.847 | 107.4 | -2.83 | -17.5 | 23.2 | 0.50 | 38.5 | 15.3 | 13.7 | 14.3 | 1.00 | – |
| Butterworth command reducer only | 0.820 | 0.8 | -2.11 | -9.4 | 19.2 | 0.44 | 34.0 | 14.8 | 12.2 | 9.0 | 0.76 | – |
| learned: command history only | 0.763 | 0.2 | -1.75 | -7.9 | 14.6 | 0.36 | 24.2 | 9.6 | 4.9 | 4.1 | 1.82 | – |
| learned: decoder probs only | 0.919 | 0.3 | -2.15 | -7.1 | 28.8 | 0.55 | 52.6 | 23.8 | 9.8 | 7.5 | 1.89 | – |
| learned: probs + command (deployed) | 0.912 | 0.3 | -2.22 | -7.5 | 39.9 | 0.63 | 63.1 | 23.2 | 7.8 | 8.0 | 1.31 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S008.png)
