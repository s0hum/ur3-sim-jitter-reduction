# Sim-in-the-loop jitter mitigation - S035

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.404; probsonly bal. acc 0.423; cmdonly bal. acc 0.280
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.818 | 111.4 | -2.67 | -17.4 | 32.8 | 0.58 | 57.3 | 24.5 | 10.7 | 23.1 | 1.25 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.793 | 23.5 | -2.21 | -11.5 | 21.9 | 0.57 | 39.6 | 17.7 | 7.0 | 9.8 | 2.27 | 0.0 |
| learned mitigator (this phase) | 0.736 | 15.4 | -1.78 | -9.7 | 19.4 | 0.57 | 31.9 | 12.5 | 3.7 | 4.3 | 1.44 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S035.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.820 | 147.7 | -2.68 | -17.8 | 32.8 | 0.58 | 57.3 | 24.5 | 10.7 | 23.1 | 1.25 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.793 | 31.1 | -2.22 | -11.6 | 22.0 | 0.56 | 39.9 | 17.8 | 6.5 | 9.8 | 2.26 | – |
| learned mitigator (this phase) | 0.736 | 20.4 | -1.78 | -9.7 | 19.4 | 0.57 | 31.9 | 12.6 | 3.7 | 4.3 | 1.44 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.818 | 119.8 | -2.67 | -17.5 | 32.8 | 0.58 | 57.3 | 24.5 | 10.7 | 23.1 | 1.25 | – |
| Butterworth command reducer only | 0.779 | 1.6 | -2.20 | -10.2 | 30.1 | 0.59 | 51.3 | 21.2 | 9.3 | 16.5 | 1.89 | – |
| learned: command history only | 0.705 | 0.2 | -1.74 | -7.8 | 8.0 | 0.50 | 13.3 | 5.3 | 1.9 | 0.0 | 0.03 | – |
| learned: decoder probs only | 0.720 | 0.3 | -1.97 | -7.6 | 29.4 | 0.66 | 41.7 | 12.3 | 3.3 | 5.5 | 1.60 | – |
| learned: probs + command (deployed) | 0.667 | 0.3 | -1.76 | -8.5 | 23.5 | 0.74 | 30.2 | 6.7 | 3.3 | 4.3 | 2.22 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S035.png)
