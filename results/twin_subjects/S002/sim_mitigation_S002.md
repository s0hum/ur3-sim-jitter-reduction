# Sim-in-the-loop jitter mitigation - S002

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.521; probsonly bal. acc 0.523; cmdonly bal. acc 0.372
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.863 | 107.9 | -2.74 | -17.5 | 20.2 | 0.44 | 46.7 | 26.5 | 8.3 | 18.7 | 1.94 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.840 | 23.5 | -2.20 | -11.9 | 16.1 | 0.43 | 38.3 | 22.3 | 8.3 | 12.8 | 2.32 | 0.0 |
| learned mitigator (this phase) | 0.674 | 12.4 | -2.05 | -8.2 | 26.9 | 0.64 | 34.8 | 7.9 | 4.9 | 6.5 | 2.45 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S002.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.865 | 142.9 | -2.86 | -18.0 | 20.2 | 0.44 | 46.7 | 26.5 | 8.3 | 18.7 | 1.94 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.840 | 31.1 | -2.21 | -12.0 | 16.2 | 0.43 | 38.6 | 22.5 | 7.3 | 12.8 | 2.30 | – |
| learned mitigator (this phase) | 0.674 | 16.4 | -2.05 | -8.3 | 26.9 | 0.64 | 34.8 | 7.9 | 4.9 | 6.5 | 2.44 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.863 | 116.0 | -2.74 | -17.5 | 20.2 | 0.44 | 46.7 | 26.5 | 8.3 | 18.7 | 1.94 | – |
| Butterworth command reducer only | 0.828 | 1.5 | -2.12 | -10.4 | 17.6 | 0.45 | 40.3 | 22.6 | 8.3 | 13.3 | 2.20 | – |
| learned: command history only | 0.713 | 0.1 | -1.93 | -6.9 | 5.0 | 0.46 | 9.3 | 4.3 | 2.0 | 1.5 | 2.70 | – |
| learned: decoder probs only | 0.671 | 0.2 | -1.87 | -6.0 | 31.0 | 0.56 | 42.1 | 11.0 | 3.9 | 4.8 | 2.49 | – |
| learned: probs + command (deployed) | 0.666 | 0.2 | -1.97 | -6.4 | 32.3 | 0.68 | 40.7 | 8.4 | 4.9 | 6.8 | 2.41 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S002.png)
