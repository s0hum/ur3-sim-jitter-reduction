# Sim-in-the-loop jitter mitigation - S073

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.230; probsonly bal. acc 0.224; cmdonly bal. acc 0.256
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.013 | 130.3 | -2.74 | -17.5 | 16.0 | 0.30 | 59.4 | 43.4 | 11.2 | 27.6 | 0.62 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.941 | 29.1 | -2.22 | -12.8 | 12.8 | 0.31 | 49.4 | 36.7 | 13.7 | 14.5 | 1.47 | 0.0 |
| learned mitigator (this phase) | 0.819 | 18.3 | -2.96 | -14.0 | 5.3 | 0.24 | 20.5 | 15.2 | 6.8 | 5.6 | 1.78 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S073.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.015 | 172.7 | -2.84 | -18.0 | 16.0 | 0.30 | 59.4 | 43.4 | 11.2 | 27.6 | 0.62 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.941 | 38.6 | -2.22 | -13.0 | 12.8 | 0.31 | 49.4 | 36.6 | 13.7 | 14.5 | 1.47 | – |
| learned mitigator (this phase) | 0.819 | 23.9 | -3.07 | -13.7 | 5.3 | 0.24 | 20.5 | 15.2 | 6.8 | 5.6 | 1.78 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.013 | 140.1 | -2.75 | -17.4 | 16.0 | 0.30 | 59.4 | 43.4 | 11.2 | 27.6 | 0.62 | – |
| Butterworth command reducer only | 0.946 | 1.1 | -2.25 | -10.2 | 13.0 | 0.30 | 51.7 | 38.7 | 13.7 | 15.3 | 1.10 | – |
| learned: command history only | 1.127 | 9.4 | -2.77 | -13.3 | 27.5 | 0.32 | 86.2 | 58.7 | 22.4 | 38.3 | 0.83 | – |
| learned: decoder probs only | 1.033 | 4.9 | -2.30 | -8.6 | 19.7 | 0.27 | 71.0 | 51.3 | 7.3 | 4.8 | 0.81 | – |
| learned: probs + command (deployed) | 1.009 | 6.6 | -2.30 | -9.9 | 22.2 | 0.31 | 71.9 | 49.7 | 10.7 | 13.6 | 1.43 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S073.png)
