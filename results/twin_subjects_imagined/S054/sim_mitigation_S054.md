# Sim-in-the-loop jitter mitigation - S054

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.201; probsonly bal. acc 0.216; cmdonly bal. acc 0.199
- output: hard, threshold 0.3, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.919 | 137.3 | -2.69 | -17.5 | 32.1 | 0.56 | 57.2 | 25.1 | 17.1 | 31.3 | 1.69 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.858 | 27.5 | -2.25 | -12.6 | 25.0 | 0.55 | 46.1 | 21.1 | 11.7 | 15.0 | 2.25 | 0.0 |
| learned mitigator (this phase) | 0.910 | 28.5 | -2.76 | -12.4 | 12.8 | 0.31 | 46.9 | 34.1 | 12.2 | 12.8 | 2.39 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S054.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.921 | 182.0 | -2.74 | -18.0 | 32.1 | 0.56 | 57.2 | 25.1 | 17.1 | 31.3 | 1.69 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.858 | 36.4 | -2.25 | -12.8 | 25.2 | 0.55 | 46.3 | 21.1 | 9.8 | 15.0 | 2.24 | – |
| learned mitigator (this phase) | 0.910 | 37.8 | -2.77 | -12.6 | 12.8 | 0.31 | 47.0 | 34.2 | 12.2 | 12.8 | 2.39 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.919 | 147.7 | -2.69 | -17.5 | 32.1 | 0.56 | 57.2 | 25.1 | 17.1 | 31.3 | 1.69 | – |
| Butterworth command reducer only | 0.869 | 1.9 | -2.28 | -10.9 | 26.3 | 0.54 | 49.2 | 22.8 | 14.1 | 18.9 | 1.97 | – |
| learned: command history only | 0.710 | 0.0 | -1.67 | -9.4 | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.990 | 0.9 | -2.28 | -8.4 | 20.3 | 0.26 | 76.7 | 56.4 | 9.8 | 14.5 | 1.96 | – |
| learned: probs + command (deployed) | 0.990 | 1.1 | -2.32 | -8.9 | 19.9 | 0.27 | 74.5 | 54.6 | 12.7 | 17.7 | 2.15 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S054.png)
