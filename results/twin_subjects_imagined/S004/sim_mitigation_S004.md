# Sim-in-the-loop jitter mitigation - S004

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.391; probsonly bal. acc 0.373; cmdonly bal. acc 0.365
- output: soft, low-pass 0.70 Hz (0.35 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.912 | 134.9 | -3.53 | -17.8 | 17.5 | 0.31 | 55.8 | 38.3 | 9.3 | 28.6 | 1.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.869 | 27.1 | -2.38 | -13.5 | 12.9 | 0.28 | 46.0 | 33.1 | 9.3 | 17.2 | 2.16 | 0.0 |
| learned mitigator (this phase) | 0.751 | 15.8 | -2.09 | -11.5 | 18.8 | 0.44 | 35.6 | 16.7 | 3.4 | 8.2 | 1.80 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S004.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.914 | 178.9 | -3.63 | -18.1 | 17.5 | 0.31 | 55.8 | 38.3 | 9.3 | 28.6 | 1.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.869 | 35.9 | -2.39 | -13.7 | 13.0 | 0.28 | 46.5 | 33.4 | 9.3 | 17.2 | 2.14 | – |
| learned mitigator (this phase) | 0.751 | 20.9 | -2.09 | -11.6 | 18.8 | 0.44 | 35.7 | 16.8 | 3.4 | 8.2 | 1.80 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.912 | 145.1 | -3.53 | -17.8 | 17.5 | 0.31 | 55.8 | 38.3 | 9.3 | 28.6 | 1.75 | – |
| Butterworth command reducer only | 0.853 | 1.9 | -2.39 | -11.6 | 13.3 | 0.29 | 44.7 | 31.5 | 9.8 | 17.7 | 2.02 | – |
| learned: command history only | 0.750 | 0.4 | -1.92 | -8.9 | 7.6 | 0.40 | 19.4 | 11.8 | 3.4 | 3.4 | 1.56 | – |
| learned: decoder probs only | 0.746 | 0.5 | -2.02 | -8.9 | 14.1 | 0.35 | 31.4 | 17.3 | 2.4 | 5.1 | 1.24 | – |
| learned: probs + command (deployed) | 0.764 | 0.6 | -2.06 | -9.0 | 20.2 | 0.42 | 43.1 | 22.9 | 4.4 | 8.2 | 1.98 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S004.png)
