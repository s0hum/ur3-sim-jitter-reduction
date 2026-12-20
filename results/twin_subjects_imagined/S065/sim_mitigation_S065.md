# Sim-in-the-loop jitter mitigation - S065

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.183; probsonly bal. acc 0.190; cmdonly bal. acc 0.204
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.959 | 134.9 | -2.99 | -17.7 | 16.8 | 0.32 | 53.0 | 36.3 | 10.3 | 28.2 | 1.44 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.900 | 28.5 | -2.29 | -12.7 | 16.0 | 0.39 | 44.4 | 28.3 | 15.4 | 15.3 | 1.41 | 0.0 |
| learned mitigator (this phase) | 0.718 | 3.1 | -1.62 | -12.6 | 1.6 | 0.29 | 5.0 | 3.3 | 2.3 | 3.6 | 2.59 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S065.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.962 | 178.8 | -3.03 | -18.0 | 16.8 | 0.32 | 53.0 | 36.3 | 10.3 | 28.2 | 1.44 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.900 | 37.8 | -2.30 | -13.0 | 16.0 | 0.39 | 44.3 | 28.3 | 15.4 | 15.3 | 1.41 | – |
| learned mitigator (this phase) | 0.718 | 3.2 | -1.63 | -12.6 | 1.6 | 0.29 | 5.0 | 3.4 | 2.3 | 3.6 | 2.59 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.960 | 145.1 | -3.00 | -17.8 | 16.8 | 0.32 | 53.0 | 36.3 | 10.3 | 28.1 | 1.44 | – |
| Butterworth command reducer only | 0.885 | 1.1 | -2.64 | -9.9 | 14.0 | 0.33 | 43.6 | 29.6 | 15.9 | 16.9 | 1.04 | – |
| learned: command history only | 1.112 | 9.9 | -2.82 | -11.7 | 17.2 | 0.22 | 77.8 | 60.6 | 24.3 | 36.3 | 1.29 | – |
| learned: decoder probs only | 0.874 | 6.7 | -2.27 | -13.0 | 10.2 | 0.23 | 44.9 | 34.7 | 9.8 | 14.6 | 2.03 | – |
| learned: probs + command (deployed) | 0.738 | 3.1 | -1.69 | -12.8 | 0.3 | 0.04 | 5.3 | 5.0 | 2.8 | 2.9 | 2.15 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S065.png)
