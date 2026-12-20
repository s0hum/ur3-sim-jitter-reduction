# Sim-in-the-loop jitter mitigation - S009

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.240; probsonly bal. acc 0.259; cmdonly bal. acc 0.236
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.943 | 117.2 | -3.79 | -17.5 | 6.6 | 0.17 | 35.6 | 29.0 | 18.0 | 19.9 | 1.49 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.837 | 24.3 | -2.30 | -10.4 | 2.3 | 0.13 | 20.1 | 17.8 | 8.3 | 6.1 | 1.01 | 0.0 |
| learned mitigator (this phase) | 0.740 | 10.2 | -1.68 | -inf | 0.0 | 0.00 | 2.9 | 2.9 | 0.5 | 0.2 | – | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S009.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.945 | 155.4 | -4.36 | -18.2 | 6.6 | 0.17 | 35.6 | 29.0 | 18.0 | 19.9 | 1.49 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.837 | 32.2 | -2.30 | -10.6 | 2.3 | 0.13 | 20.1 | 17.8 | 8.3 | 6.1 | 1.01 | – |
| learned mitigator (this phase) | 0.740 | 13.5 | -1.62 | -inf | 0.0 | 0.00 | 2.9 | 2.9 | 0.5 | 0.2 | – | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.943 | 126.1 | -3.80 | -17.6 | 6.6 | 0.17 | 35.6 | 29.0 | 18.0 | 19.9 | 1.49 | – |
| Butterworth command reducer only | 0.869 | 0.4 | -2.32 | -8.9 | 3.7 | 0.13 | 24.3 | 20.6 | 11.7 | 8.7 | 2.57 | – |
| learned: command history only | 1.187 | 9.9 | -2.62 | -13.9 | 19.5 | 0.22 | 87.2 | 67.7 | 31.7 | 34.7 | 0.72 | – |
| learned: decoder probs only | 0.736 | 1.1 | -1.57 | -12.4 | 0.0 | 0.00 | 3.0 | 3.0 | 1.0 | 0.0 | – | – |
| learned: probs + command (deployed) | 0.785 | 2.7 | -2.02 | -12.9 | 0.2 | 0.03 | 9.5 | 9.3 | 2.4 | 1.5 | 3.06 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S009.png)
