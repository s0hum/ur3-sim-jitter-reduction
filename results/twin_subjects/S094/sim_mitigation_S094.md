# Sim-in-the-loop jitter mitigation - S094

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.521; probsonly bal. acc 0.534; cmdonly bal. acc 0.477
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.764 | 94.2 | -2.20 | -17.1 | 30.5 | 0.55 | 49.2 | 18.7 | 2.4 | 14.8 | 1.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.740 | 11.0 | -2.10 | -10.4 | 21.2 | 0.54 | 32.0 | 10.8 | 5.4 | 8.7 | 2.27 | 0.0 |
| learned mitigator (this phase) | 0.707 | 17.6 | -1.83 | -9.1 | 34.7 | 0.81 | 43.0 | 8.3 | 4.4 | 9.0 | 1.63 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S094.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.765 | 125.0 | -2.38 | -17.5 | 30.5 | 0.55 | 49.2 | 18.7 | 2.4 | 14.8 | 1.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.740 | 14.5 | -2.10 | -10.5 | 21.4 | 0.54 | 32.4 | 11.0 | 5.4 | 8.7 | 2.25 | – |
| learned mitigator (this phase) | 0.707 | 23.4 | -1.83 | -9.1 | 34.8 | 0.81 | 43.0 | 8.3 | 4.4 | 9.0 | 1.62 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.764 | 101.4 | -2.19 | -17.1 | 30.5 | 0.55 | 49.2 | 18.7 | 2.4 | 14.8 | 1.75 | – |
| Butterworth command reducer only | 0.755 | 1.3 | -2.03 | -10.1 | 25.6 | 0.56 | 40.3 | 14.7 | 3.4 | 9.7 | 2.32 | – |
| learned: command history only | 0.769 | 0.3 | -1.76 | -6.8 | 18.2 | 0.51 | 32.0 | 13.8 | 5.4 | 7.5 | 2.50 | – |
| learned: decoder probs only | 0.673 | 0.3 | -2.02 | -7.2 | 53.3 | 0.82 | 64.9 | 11.6 | 5.4 | 8.5 | 0.88 | – |
| learned: probs + command (deployed) | 0.749 | 0.3 | -1.94 | -7.5 | 32.9 | 0.74 | 44.2 | 11.3 | 4.9 | 8.7 | 1.39 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S094.png)
