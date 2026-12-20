# Sim-in-the-loop jitter mitigation - S031

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.421; probsonly bal. acc 0.426; cmdonly bal. acc 0.327
- output: hard, threshold 0.6, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.847 | 116.4 | -2.86 | -17.5 | 28.6 | 0.51 | 57.1 | 28.5 | 5.9 | 21.3 | 1.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.809 | 26.5 | -2.12 | -12.6 | 25.0 | 0.53 | 48.3 | 23.3 | 8.8 | 15.8 | 2.09 | 0.0 |
| learned mitigator (this phase) | 0.744 | 9.1 | -1.82 | -9.0 | 15.2 | 0.56 | 27.3 | 12.1 | 5.9 | 6.5 | 1.78 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S031.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.849 | 154.3 | -2.86 | -17.9 | 28.6 | 0.51 | 57.1 | 28.5 | 5.9 | 21.3 | 1.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.809 | 35.1 | -2.12 | -12.8 | 25.2 | 0.53 | 48.8 | 23.5 | 8.3 | 15.8 | 2.10 | – |
| learned mitigator (this phase) | 0.744 | 12.0 | -1.82 | -8.9 | 15.2 | 0.56 | 27.3 | 12.1 | 5.9 | 6.5 | 1.77 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.847 | 125.2 | -2.86 | -17.6 | 28.6 | 0.51 | 57.1 | 28.5 | 5.9 | 21.3 | 1.75 | – |
| Butterworth command reducer only | 0.807 | 1.6 | -2.05 | -10.5 | 25.2 | 0.53 | 48.7 | 23.5 | 8.8 | 15.0 | 2.07 | – |
| learned: command history only | 0.723 | 0.1 | -1.67 | -8.3 | 1.8 | 0.50 | 2.8 | 1.1 | 2.0 | 0.0 | 3.30 | – |
| learned: decoder probs only | 0.717 | 0.3 | -1.69 | -7.7 | 22.3 | 0.69 | 31.7 | 9.4 | 2.4 | 5.3 | 1.85 | – |
| learned: probs + command (deployed) | 0.749 | 0.3 | -1.92 | -7.6 | 21.2 | 0.58 | 36.2 | 15.0 | 2.4 | 6.5 | 1.78 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S031.png)
