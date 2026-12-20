# Sim-in-the-loop jitter mitigation - S074

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.236; probsonly bal. acc 0.252; cmdonly bal. acc 0.210
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.059 | 128.6 | -2.80 | -17.1 | 8.9 | 0.19 | 55.3 | 46.3 | 10.2 | 21.8 | 0.81 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.897 | 23.7 | -2.07 | -9.1 | 13.3 | 0.38 | 39.0 | 25.7 | 5.4 | 5.3 | 0.40 | 0.0 |
| learned mitigator (this phase) | 0.797 | 17.8 | -2.37 | -13.5 | 9.3 | 0.41 | 24.6 | 15.2 | 5.9 | 5.1 | 1.97 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S074.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.061 | 170.5 | -2.94 | -17.7 | 8.9 | 0.19 | 55.3 | 46.3 | 10.2 | 21.8 | 0.81 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.897 | 31.4 | -2.07 | -9.3 | 13.3 | 0.38 | 39.0 | 25.7 | 5.4 | 5.3 | 0.40 | – |
| learned mitigator (this phase) | 0.797 | 23.4 | -2.45 | -13.6 | 9.3 | 0.41 | 24.5 | 15.2 | 5.9 | 5.1 | 1.97 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.059 | 138.3 | -2.80 | -17.0 | 8.9 | 0.19 | 55.3 | 46.3 | 10.2 | 21.8 | 0.81 | – |
| Butterworth command reducer only | 0.987 | 0.9 | -2.47 | -10.2 | 10.1 | 0.23 | 51.5 | 41.4 | 14.1 | 13.6 | 0.00 | – |
| learned: command history only | 0.718 | 1.0 | -1.53 | -12.7 | 1.2 | 0.53 | 2.2 | 1.0 | 0.5 | 0.0 | 3.28 | – |
| learned: decoder probs only | 1.220 | 7.6 | -2.61 | -11.7 | 22.2 | 0.23 | 95.8 | 73.6 | 16.1 | 17.7 | 1.17 | – |
| learned: probs + command (deployed) | 0.840 | 3.8 | -2.25 | -12.5 | 4.3 | 0.35 | 25.6 | 21.3 | 6.3 | 4.8 | 2.25 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S074.png)
