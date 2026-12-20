# Sim-in-the-loop jitter mitigation - S070

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.358; probsonly bal. acc 0.365; cmdonly bal. acc 0.314
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.935 | 135.6 | -2.56 | -17.2 | 28.4 | 0.44 | 70.8 | 42.4 | 8.3 | 28.6 | 1.87 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.909 | 27.8 | -2.26 | -12.8 | 22.2 | 0.44 | 57.6 | 35.5 | 9.8 | 14.3 | 2.08 | 0.0 |
| learned mitigator (this phase) | 0.825 | 28.6 | -2.14 | -11.5 | 17.4 | 0.41 | 35.3 | 17.9 | 9.8 | 7.3 | 0.99 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S070.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.937 | 179.8 | -2.62 | -17.9 | 28.4 | 0.44 | 70.8 | 42.4 | 8.3 | 28.6 | 1.87 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.909 | 36.8 | -2.26 | -13.0 | 22.3 | 0.44 | 58.0 | 35.6 | 9.3 | 14.3 | 2.06 | – |
| learned mitigator (this phase) | 0.826 | 38.0 | -2.14 | -11.8 | 17.4 | 0.41 | 35.4 | 18.0 | 9.3 | 7.3 | 0.99 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.935 | 145.9 | -2.57 | -17.2 | 28.4 | 0.44 | 70.8 | 42.4 | 8.3 | 28.6 | 1.87 | – |
| Butterworth command reducer only | 0.897 | 3.3 | -2.33 | -12.0 | 26.2 | 0.45 | 64.8 | 38.7 | 19.5 | 25.0 | 2.10 | – |
| learned: command history only | 0.712 | 0.2 | -1.97 | -8.7 | 1.4 | 0.62 | 2.3 | 0.9 | 1.5 | 0.0 | 3.30 | – |
| learned: decoder probs only | 0.955 | 0.3 | -2.12 | -7.8 | 24.4 | 0.36 | 66.0 | 41.6 | 7.3 | 5.8 | 0.30 | – |
| learned: probs + command (deployed) | 0.950 | 0.3 | -2.09 | -7.5 | 25.2 | 0.37 | 69.2 | 44.0 | 8.3 | 5.6 | 1.46 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S070.png)
