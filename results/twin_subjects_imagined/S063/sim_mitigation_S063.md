# Sim-in-the-loop jitter mitigation - S063

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.354; probsonly bal. acc 0.352; cmdonly bal. acc 0.342
- output: hard, threshold 0.6, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.908 | 123.0 | -2.61 | -17.3 | 11.8 | 0.27 | 36.2 | 24.4 | 9.8 | 23.5 | 1.31 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.862 | 17.4 | -1.95 | -10.8 | 1.4 | 0.06 | 18.2 | 16.7 | 3.4 | 1.7 | 1.65 | 0.0 |
| learned mitigator (this phase) | 0.720 | 6.2 | -1.58 | -10.6 | 0.0 | 0.00 | 1.9 | 1.9 | 0.5 | 0.0 | – | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S063.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.910 | 163.2 | -2.86 | -17.9 | 11.8 | 0.27 | 36.2 | 24.4 | 9.8 | 23.5 | 1.31 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.862 | 23.0 | -1.95 | -11.0 | 1.4 | 0.06 | 18.2 | 16.8 | 3.4 | 1.7 | 1.65 | – |
| learned mitigator (this phase) | 0.720 | 8.2 | -1.64 | -10.4 | 0.0 | 0.00 | 1.9 | 1.9 | 0.5 | 0.0 | – | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.908 | 132.3 | -2.62 | -17.3 | 11.8 | 0.27 | 36.2 | 24.4 | 9.8 | 23.5 | 1.31 | – |
| Butterworth command reducer only | 0.839 | 0.4 | -2.05 | -8.3 | 7.5 | 0.24 | 26.6 | 19.1 | 9.8 | 8.5 | 1.07 | – |
| learned: command history only | 0.720 | 0.1 | -1.76 | -8.5 | 1.5 | 0.50 | 2.4 | 1.0 | 1.5 | 0.7 | 0.13 | – |
| learned: decoder probs only | 0.712 | 0.0 | -1.58 | -7.5 | 0.0 | 0.00 | 0.8 | 0.8 | 0.0 | 0.0 | – | – |
| learned: probs + command (deployed) | 0.714 | 0.1 | -1.70 | -8.1 | 0.0 | 0.00 | 0.5 | 0.5 | 1.0 | 0.0 | – | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S063.png)
