# Sim-in-the-loop jitter mitigation - S007

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.508; probsonly bal. acc 0.525; cmdonly bal. acc 0.491
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.788 | 92.9 | -2.56 | -17.2 | 48.7 | 0.71 | 70.7 | 22.0 | 8.9 | 16.2 | 1.62 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.757 | 10.5 | -2.18 | -10.5 | 38.9 | 0.71 | 55.8 | 16.9 | 8.9 | 11.7 | 2.21 | 0.0 |
| learned mitigator (this phase) | 0.700 | 18.5 | -2.09 | -8.7 | 55.1 | 0.82 | 68.1 | 13.0 | 8.9 | 9.3 | 0.46 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S007.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.789 | 123.2 | -2.56 | -17.8 | 48.7 | 0.71 | 70.7 | 22.0 | 8.9 | 16.2 | 1.62 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.756 | 13.6 | -2.19 | -10.5 | 39.1 | 0.71 | 56.1 | 17.0 | 8.4 | 11.7 | 2.19 | – |
| learned mitigator (this phase) | 0.700 | 24.5 | -2.09 | -8.8 | 55.2 | 0.82 | 68.1 | 13.0 | 8.9 | 9.3 | 0.46 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.788 | 100.0 | -2.56 | -17.3 | 48.7 | 0.71 | 70.7 | 22.0 | 8.9 | 16.2 | 1.62 | – |
| Butterworth command reducer only | 0.780 | 1.3 | -2.16 | -9.7 | 44.5 | 0.69 | 66.4 | 21.9 | 6.1 | 15.0 | 1.99 | – |
| learned: command history only | 0.799 | 0.3 | -1.95 | -7.4 | 35.2 | 0.67 | 54.3 | 19.1 | 3.7 | 10.0 | 2.55 | – |
| learned: decoder probs only | 0.673 | 0.3 | -2.09 | -7.2 | 63.6 | 0.87 | 73.9 | 10.3 | 8.4 | 7.9 | 0.50 | – |
| learned: probs + command (deployed) | 0.688 | 0.4 | -2.08 | -6.9 | 59.5 | 0.85 | 70.8 | 11.3 | 9.3 | 9.5 | 0.35 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S007.png)
