# Sim-in-the-loop jitter mitigation - S090

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.242; probsonly bal. acc 0.253; cmdonly bal. acc 0.228
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.023 | 144.1 | -4.02 | -17.4 | 14.0 | 0.21 | 61.3 | 47.4 | 16.1 | 33.9 | 0.99 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.901 | 23.9 | -2.01 | -11.2 | 8.8 | 0.19 | 34.8 | 26.1 | 4.9 | 5.8 | 1.58 | 0.0 |
| learned mitigator (this phase) | 0.747 | 3.2 | -1.85 | -12.7 | 3.0 | 0.35 | 8.9 | 5.9 | 3.4 | 2.2 | 0.24 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S090.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.026 | 191.0 | -4.18 | -18.0 | 14.0 | 0.21 | 61.3 | 47.4 | 16.1 | 33.9 | 0.99 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.901 | 31.7 | -2.01 | -11.3 | 8.8 | 0.19 | 34.8 | 26.1 | 4.9 | 5.8 | 1.58 | – |
| learned mitigator (this phase) | 0.747 | 3.3 | -1.84 | -12.7 | 3.0 | 0.35 | 8.9 | 5.9 | 3.4 | 2.2 | 0.24 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.024 | 155.1 | -4.03 | -17.3 | 14.0 | 0.21 | 61.3 | 47.3 | 16.1 | 33.9 | 0.99 | – |
| Butterworth command reducer only | 0.936 | 1.2 | -2.51 | -10.1 | 11.0 | 0.19 | 50.5 | 39.5 | 16.6 | 18.7 | 1.65 | – |
| learned: command history only | 1.157 | 9.9 | -2.69 | -11.4 | 25.8 | 0.31 | 84.5 | 58.7 | 22.9 | 34.2 | 0.89 | – |
| learned: decoder probs only | 1.132 | 7.9 | -2.62 | -13.1 | 24.4 | 0.28 | 86.6 | 62.2 | 19.5 | 21.1 | 0.64 | – |
| learned: probs + command (deployed) | 0.791 | 4.2 | -1.85 | -12.8 | 3.9 | 0.26 | 14.0 | 10.1 | 6.3 | 3.9 | 0.39 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S090.png)
