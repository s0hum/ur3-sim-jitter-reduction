# Sim-in-the-loop jitter mitigation - S083

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.279; probsonly bal. acc 0.303; cmdonly bal. acc 0.398
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.048 | 126.3 | -2.57 | -17.4 | 15.1 | 0.22 | 70.8 | 55.7 | 14.0 | 26.5 | 1.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.969 | 27.3 | -2.45 | -12.0 | 9.3 | 0.17 | 51.2 | 41.9 | 10.3 | 10.5 | 1.52 | 0.0 |
| learned mitigator (this phase) | 1.049 | 33.9 | -2.69 | -14.9 | 15.5 | 0.22 | 70.7 | 55.2 | 18.7 | 23.6 | 1.90 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S083.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.050 | 167.3 | -2.68 | -18.0 | 15.1 | 0.22 | 70.8 | 55.7 | 14.0 | 26.5 | 1.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.969 | 36.2 | -2.45 | -12.1 | 9.3 | 0.17 | 51.4 | 42.0 | 9.8 | 10.5 | 1.52 | – |
| learned mitigator (this phase) | 1.050 | 44.3 | -2.71 | -15.2 | 15.5 | 0.22 | 70.7 | 55.2 | 18.2 | 23.6 | 1.89 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.048 | 135.8 | -2.57 | -17.4 | 15.1 | 0.22 | 70.8 | 55.7 | 14.0 | 26.5 | 1.75 | – |
| Butterworth command reducer only | 1.004 | 1.7 | -2.35 | -11.2 | 13.5 | 0.21 | 65.4 | 52.0 | 15.4 | 18.8 | 1.37 | – |
| learned: command history only | 1.087 | 9.2 | -2.57 | -14.3 | 16.6 | 0.21 | 79.8 | 63.2 | 20.1 | 26.0 | 1.57 | – |
| learned: decoder probs only | 1.123 | 7.3 | -2.63 | -10.5 | 19.1 | 0.22 | 87.0 | 67.9 | 15.4 | 17.9 | 2.16 | – |
| learned: probs + command (deployed) | 1.129 | 9.0 | -2.63 | -12.6 | 17.3 | 0.20 | 85.3 | 67.9 | 20.1 | 23.6 | 2.01 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S083.png)
