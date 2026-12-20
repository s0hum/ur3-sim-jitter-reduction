# Sim-in-the-loop jitter mitigation - S037

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.260; probsonly bal. acc 0.237; cmdonly bal. acc 0.249
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.844 | 108.3 | -2.55 | -17.5 | 13.8 | 0.33 | 41.0 | 27.2 | 4.9 | 17.5 | 2.12 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.826 | 25.4 | -2.05 | -12.7 | 10.6 | 0.34 | 31.0 | 20.4 | 7.8 | 9.7 | 2.17 | 0.0 |
| learned mitigator (this phase) | 0.840 | 21.8 | -2.38 | -13.9 | 9.5 | 0.26 | 35.7 | 26.3 | 6.3 | 12.8 | 0.63 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S037.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.846 | 143.6 | -2.65 | -18.0 | 13.8 | 0.33 | 41.0 | 27.2 | 4.9 | 17.5 | 2.12 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.826 | 33.7 | -2.06 | -12.9 | 10.7 | 0.34 | 31.3 | 20.5 | 7.8 | 9.7 | 2.16 | – |
| learned mitigator (this phase) | 0.840 | 28.5 | -2.39 | -14.1 | 9.5 | 0.26 | 35.8 | 26.3 | 6.3 | 12.8 | 0.63 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.844 | 116.5 | -2.56 | -17.6 | 13.7 | 0.33 | 41.0 | 27.2 | 4.9 | 17.5 | 2.12 | – |
| Butterworth command reducer only | 0.814 | 2.6 | -2.12 | -11.8 | 11.4 | 0.32 | 34.5 | 23.1 | 7.8 | 14.1 | 2.42 | – |
| learned: command history only | 0.978 | 7.0 | -2.32 | -12.8 | 7.8 | 0.18 | 43.9 | 36.1 | 12.2 | 22.1 | 2.25 | – |
| learned: decoder probs only | 0.842 | 5.3 | -2.22 | -12.8 | 20.3 | 0.36 | 54.4 | 34.2 | 4.9 | 9.5 | 1.25 | – |
| learned: probs + command (deployed) | 0.919 | 6.5 | -2.28 | -12.9 | 20.8 | 0.33 | 63.8 | 43.1 | 7.3 | 16.0 | 1.22 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S037.png)
