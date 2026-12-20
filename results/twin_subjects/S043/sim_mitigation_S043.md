# Sim-in-the-loop jitter mitigation - S043

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.353; probsonly bal. acc 0.371; cmdonly bal. acc 0.384
- output: hard, threshold 0, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.864 | 127.7 | -2.79 | -17.6 | 33.4 | 0.54 | 58.2 | 24.8 | 10.7 | 25.7 | 1.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.845 | 24.1 | -2.77 | -12.8 | 28.9 | 0.54 | 50.7 | 21.9 | 11.2 | 13.6 | 0.83 | 0.0 |
| learned mitigator (this phase) | 0.853 | 21.6 | -2.00 | -10.3 | 24.9 | 0.46 | 53.8 | 29.0 | 9.3 | 9.2 | 1.02 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S043.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.867 | 169.4 | -2.89 | -18.2 | 33.4 | 0.54 | 58.2 | 24.8 | 10.7 | 25.7 | 1.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.845 | 31.9 | -2.79 | -13.0 | 29.1 | 0.54 | 51.1 | 22.0 | 11.2 | 13.6 | 0.81 | – |
| learned mitigator (this phase) | 0.853 | 28.6 | -2.00 | -10.4 | 24.9 | 0.46 | 53.8 | 28.9 | 9.3 | 9.2 | 1.02 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.865 | 137.4 | -2.81 | -17.6 | 33.4 | 0.54 | 58.2 | 24.8 | 10.7 | 25.7 | 1.00 | – |
| Butterworth command reducer only | 0.837 | 2.2 | -2.50 | -11.4 | 31.3 | 0.56 | 52.6 | 21.2 | 11.2 | 12.8 | 0.83 | – |
| learned: command history only | 0.910 | 0.5 | -2.20 | -8.2 | 36.6 | 0.49 | 74.8 | 38.2 | 12.7 | 13.8 | 0.84 | – |
| learned: decoder probs only | 0.881 | 0.4 | -1.91 | -7.4 | 37.0 | 0.50 | 73.7 | 36.7 | 6.3 | 11.2 | 1.07 | – |
| learned: probs + command (deployed) | 0.867 | 0.4 | -1.92 | -7.6 | 38.3 | 0.54 | 71.5 | 33.2 | 7.8 | 11.4 | 1.15 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S043.png)
