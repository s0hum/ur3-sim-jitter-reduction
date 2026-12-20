# Sim-in-the-loop jitter mitigation - S046

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.573; probsonly bal. acc 0.599; cmdonly bal. acc 0.348
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.755 | 84.7 | -2.72 | -17.2 | 26.1 | 0.66 | 38.9 | 12.8 | 8.9 | 10.0 | 1.51 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.743 | 27.5 | -2.25 | -11.8 | 21.3 | 0.62 | 33.8 | 12.6 | 7.5 | 8.8 | 1.97 | 0.0 |
| learned mitigator (this phase) | 0.706 | 17.9 | -1.97 | -9.0 | 28.1 | 0.67 | 41.5 | 13.4 | 3.7 | 6.4 | 2.17 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S046.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.756 | 112.3 | -2.89 | -17.9 | 26.1 | 0.66 | 38.9 | 12.8 | 8.9 | 10.0 | 1.51 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.743 | 36.4 | -2.26 | -12.0 | 21.6 | 0.62 | 34.3 | 12.7 | 7.5 | 8.8 | 1.96 | – |
| learned mitigator (this phase) | 0.706 | 23.7 | -1.97 | -9.1 | 28.2 | 0.67 | 41.6 | 13.4 | 3.7 | 6.4 | 2.16 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.755 | 91.1 | -2.71 | -17.3 | 26.1 | 0.66 | 38.9 | 12.8 | 8.9 | 10.0 | 1.51 | – |
| Butterworth command reducer only | 0.742 | 1.2 | -2.10 | -9.3 | 23.2 | 0.64 | 35.9 | 12.7 | 8.4 | 8.3 | 1.83 | – |
| learned: command history only | 0.698 | 0.2 | -1.91 | -5.0 | 10.5 | 0.56 | 14.7 | 4.2 | 1.9 | 2.6 | 2.76 | – |
| learned: decoder probs only | 0.703 | 0.2 | -1.97 | -6.2 | 36.6 | 0.71 | 51.5 | 14.9 | 4.7 | 7.9 | 2.13 | – |
| learned: probs + command (deployed) | 0.720 | 0.2 | -1.98 | -6.9 | 36.2 | 0.71 | 52.1 | 15.9 | 5.6 | 9.3 | 2.22 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S046.png)
