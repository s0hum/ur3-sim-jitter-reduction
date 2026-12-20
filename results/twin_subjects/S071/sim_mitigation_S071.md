# Sim-in-the-loop jitter mitigation - S071

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.315; probsonly bal. acc 0.336; cmdonly bal. acc 0.352
- output: hard, threshold 0, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.850 | 88.2 | -2.47 | -inf | 12.3 | 0.31 | 41.3 | 29.0 | 11.7 | 11.7 | 1.50 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.814 | 22.6 | -2.08 | -10.6 | 10.9 | 0.33 | 34.2 | 23.3 | 6.5 | 6.4 | 1.72 | 0.0 |
| learned mitigator (this phase) | 0.850 | 20.4 | -2.04 | -11.2 | 12.4 | 0.33 | 39.6 | 27.2 | 7.0 | 9.5 | 1.12 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S071.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.851 | 117.0 | -2.55 | -17.8 | 12.3 | 0.31 | 41.3 | 29.0 | 11.7 | 11.7 | 1.50 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.814 | 30.0 | -2.08 | -10.7 | 11.1 | 0.34 | 34.4 | 23.4 | 6.5 | 6.4 | 1.70 | – |
| learned mitigator (this phase) | 0.850 | 27.0 | -2.04 | -11.4 | 12.4 | 0.33 | 39.6 | 27.2 | 7.0 | 9.5 | 1.12 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.850 | 94.9 | -2.47 | -inf | 12.3 | 0.31 | 41.3 | 29.0 | 11.7 | 11.7 | 1.50 | – |
| Butterworth command reducer only | 0.817 | 1.3 | -2.02 | -9.9 | 12.5 | 0.34 | 38.7 | 26.2 | 11.2 | 8.8 | 1.69 | – |
| learned: command history only | 1.045 | 0.3 | -2.29 | 1.5 | 27.9 | 0.30 | 89.0 | 61.1 | 8.9 | 10.0 | 1.41 | – |
| learned: decoder probs only | 0.909 | 0.4 | -2.06 | -7.3 | 26.1 | 0.38 | 68.2 | 42.1 | 7.9 | 9.3 | 1.59 | – |
| learned: probs + command (deployed) | 0.869 | 0.4 | -2.01 | -7.5 | 25.3 | 0.41 | 62.3 | 36.9 | 8.4 | 9.5 | 1.20 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S071.png)
