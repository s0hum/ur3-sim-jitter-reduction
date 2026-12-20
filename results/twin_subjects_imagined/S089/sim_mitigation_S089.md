# Sim-in-the-loop jitter mitigation - S089

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.235; probsonly bal. acc 0.234; cmdonly bal. acc 0.273
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.992 | 135.7 | -3.38 | -17.8 | 18.2 | 0.32 | 56.3 | 38.2 | 13.3 | 27.6 | 0.88 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.888 | 26.3 | -2.18 | -12.6 | 17.8 | 0.47 | 36.4 | 18.7 | 8.4 | 10.4 | 0.88 | 0.0 |
| learned mitigator (this phase) | 0.843 | 17.3 | -2.74 | -13.8 | 7.5 | 0.23 | 32.5 | 25.0 | 6.4 | 7.0 | 0.97 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S089.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.995 | 179.9 | -3.47 | -18.2 | 18.2 | 0.32 | 56.3 | 38.2 | 13.3 | 27.6 | 0.88 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.889 | 34.8 | -2.20 | -12.9 | 17.8 | 0.47 | 36.6 | 18.8 | 8.4 | 10.4 | 0.86 | – |
| learned mitigator (this phase) | 0.843 | 22.5 | -2.74 | -13.9 | 7.5 | 0.23 | 32.5 | 25.0 | 6.9 | 7.0 | 0.97 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.993 | 146.0 | -3.38 | -17.8 | 18.2 | 0.32 | 56.3 | 38.2 | 13.3 | 27.6 | 0.88 | – |
| Butterworth command reducer only | 0.938 | 3.3 | -2.64 | -12.1 | 18.0 | 0.34 | 51.2 | 33.2 | 21.7 | 23.8 | 1.01 | – |
| learned: command history only | 1.066 | 10.2 | -2.87 | -14.1 | 10.5 | 0.18 | 56.3 | 45.8 | 30.6 | 35.4 | 0.89 | – |
| learned: decoder probs only | 0.952 | 6.4 | -2.60 | -12.5 | 12.4 | 0.20 | 60.3 | 47.9 | 10.4 | 10.4 | 1.11 | – |
| learned: probs + command (deployed) | 0.934 | 7.5 | -2.95 | -13.2 | 12.1 | 0.21 | 56.2 | 44.0 | 11.8 | 17.0 | 1.12 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S089.png)
