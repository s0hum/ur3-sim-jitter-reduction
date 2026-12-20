# Sim-in-the-loop jitter mitigation - S080

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.165; probsonly bal. acc 0.168; cmdonly bal. acc 0.193
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.916 | 143.1 | -2.40 | -17.4 | 34.8 | 0.42 | 69.3 | 34.5 | 7.3 | 29.3 | 0.94 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.839 | 25.7 | -2.12 | -11.1 | 26.6 | 0.46 | 44.3 | 17.7 | 6.3 | 7.0 | 1.08 | 0.0 |
| learned mitigator (this phase) | 0.719 | 12.3 | -1.74 | -13.3 | 1.7 | 0.52 | 4.6 | 2.9 | 2.4 | 1.2 | 2.70 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S080.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.919 | 189.8 | -2.44 | -17.7 | 34.8 | 0.42 | 69.3 | 34.5 | 7.3 | 29.3 | 0.94 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.839 | 34.1 | -2.12 | -11.2 | 26.7 | 0.46 | 44.4 | 17.7 | 5.9 | 7.0 | 1.06 | – |
| learned mitigator (this phase) | 0.719 | 16.2 | -1.74 | -13.4 | 1.7 | 0.52 | 4.6 | 2.9 | 2.4 | 1.2 | 2.70 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.917 | 154.0 | -2.40 | -17.2 | 34.9 | 0.42 | 69.3 | 34.5 | 7.3 | 29.3 | 0.94 | – |
| Butterworth command reducer only | 0.842 | 2.0 | -2.23 | -11.6 | 32.2 | 0.44 | 58.6 | 26.4 | 16.6 | 17.5 | 0.94 | – |
| learned: command history only | 0.716 | 2.5 | -1.83 | -inf | 0.8 | 0.29 | 2.5 | 1.8 | 2.9 | 1.5 | 0.85 | – |
| learned: decoder probs only | 0.810 | 2.8 | -1.79 | -inf | 8.6 | 0.25 | 20.1 | 11.5 | 3.9 | 0.2 | 2.16 | – |
| learned: probs + command (deployed) | 0.827 | 3.9 | -2.89 | -12.1 | 7.9 | 0.26 | 22.0 | 14.1 | 5.4 | 2.4 | 2.34 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S080.png)
