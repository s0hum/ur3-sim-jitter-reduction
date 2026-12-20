# Sim-in-the-loop jitter mitigation - S096

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.371; probsonly bal. acc 0.394; cmdonly bal. acc 0.343
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.941 | 135.1 | -3.25 | -17.7 | 28.9 | 0.40 | 67.1 | 38.2 | 18.2 | 24.8 | 0.38 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.860 | 28.7 | -2.38 | -13.7 | 27.2 | 0.44 | 56.8 | 29.6 | 12.1 | 12.6 | 0.53 | 0.0 |
| learned mitigator (this phase) | 0.844 | 29.7 | -2.38 | -12.1 | 26.5 | 0.45 | 60.8 | 34.3 | 8.4 | 7.9 | 0.11 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S096.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.944 | 179.0 | -3.24 | -18.1 | 28.9 | 0.40 | 67.1 | 38.2 | 18.2 | 24.8 | 0.38 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.860 | 38.0 | -2.38 | -14.0 | 27.2 | 0.44 | 57.0 | 29.8 | 12.1 | 12.6 | 0.51 | – |
| learned mitigator (this phase) | 0.844 | 39.3 | -2.41 | -12.4 | 26.6 | 0.45 | 61.0 | 34.4 | 8.4 | 7.9 | 0.11 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.941 | 145.3 | -3.24 | -17.8 | 28.9 | 0.40 | 67.1 | 38.2 | 18.2 | 24.8 | 0.38 | – |
| Butterworth command reducer only | 0.879 | 1.9 | -2.48 | -11.4 | 25.9 | 0.41 | 59.0 | 33.0 | 16.3 | 17.2 | 0.24 | – |
| learned: command history only | 0.804 | 0.4 | -2.05 | -9.2 | 18.9 | 0.38 | 41.9 | 23.0 | 7.0 | 7.2 | 0.82 | – |
| learned: decoder probs only | 0.934 | 0.4 | -2.25 | -7.1 | 32.7 | 0.39 | 78.7 | 46.0 | 8.9 | 7.4 | 0.80 | – |
| learned: probs + command (deployed) | 0.928 | 0.4 | -2.14 | -7.9 | 34.1 | 0.41 | 75.4 | 41.3 | 8.9 | 8.3 | 0.33 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S096.png)
