# Sim-in-the-loop jitter mitigation - S104

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.180; probsonly bal. acc 0.181; cmdonly bal. acc 0.216
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.987 | 137.0 | -2.55 | -17.5 | 24.5 | 0.42 | 66.2 | 41.7 | 10.2 | 29.8 | 1.38 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.917 | 35.0 | -2.38 | -13.3 | 21.3 | 0.44 | 55.8 | 34.5 | 18.0 | 19.6 | 1.48 | 0.0 |
| learned mitigator (this phase) | 1.069 | 35.6 | -2.69 | -14.5 | 24.6 | 0.29 | 83.8 | 59.2 | 22.4 | 29.1 | 0.68 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S104.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.989 | 181.7 | -2.61 | -17.9 | 24.5 | 0.42 | 66.2 | 41.7 | 10.2 | 29.8 | 1.38 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.917 | 46.4 | -2.38 | -13.5 | 21.4 | 0.44 | 56.1 | 34.6 | 17.1 | 19.6 | 1.46 | – |
| learned mitigator (this phase) | 1.069 | 46.5 | -2.69 | -14.8 | 24.5 | 0.29 | 83.7 | 59.2 | 22.4 | 29.1 | 0.67 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.987 | 147.4 | -2.54 | -17.4 | 24.5 | 0.42 | 66.2 | 41.7 | 10.2 | 29.8 | 1.38 | – |
| Butterworth command reducer only | 0.929 | 1.9 | -2.39 | -11.4 | 20.6 | 0.41 | 56.9 | 36.3 | 17.1 | 20.8 | 1.42 | – |
| learned: command history only | 1.116 | 9.8 | -2.71 | -14.4 | 26.3 | 0.29 | 90.3 | 64.0 | 19.5 | 38.5 | 0.85 | – |
| learned: decoder probs only | 0.796 | 4.1 | -1.92 | -11.9 | 6.4 | 0.24 | 26.3 | 19.9 | 4.4 | 5.1 | 1.97 | – |
| learned: probs + command (deployed) | 1.085 | 8.2 | -2.59 | -14.1 | 31.1 | 0.32 | 93.7 | 62.6 | 14.1 | 27.1 | 0.67 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S104.png)
