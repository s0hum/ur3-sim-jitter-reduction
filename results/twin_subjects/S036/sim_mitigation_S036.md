# Sim-in-the-loop jitter mitigation - S036

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.372; probsonly bal. acc 0.418; cmdonly bal. acc 0.376
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.885 | 106.1 | -3.32 | -17.6 | 6.9 | 0.17 | 44.4 | 37.5 | 6.8 | 19.2 | 2.19 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.849 | 24.8 | -2.32 | -12.8 | 4.2 | 0.14 | 35.1 | 30.8 | 7.8 | 9.7 | 2.84 | 0.0 |
| learned mitigator (this phase) | 0.799 | 13.0 | -1.88 | -10.2 | 1.3 | 0.08 | 25.8 | 24.5 | 2.4 | 4.6 | 2.36 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S036.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.886 | 140.7 | -3.45 | -18.1 | 6.9 | 0.17 | 44.4 | 37.5 | 6.8 | 19.2 | 2.19 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.849 | 32.9 | -2.33 | -13.0 | 4.3 | 0.14 | 35.4 | 31.1 | 7.3 | 9.7 | 2.82 | – |
| learned mitigator (this phase) | 0.799 | 17.2 | -1.94 | -10.0 | 1.3 | 0.08 | 25.8 | 24.5 | 2.4 | 4.6 | 2.35 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.885 | 114.1 | -3.32 | -17.7 | 6.9 | 0.17 | 44.4 | 37.5 | 6.8 | 19.1 | 2.19 | – |
| Butterworth command reducer only | 0.845 | 1.5 | -2.40 | -10.9 | 4.8 | 0.15 | 37.1 | 32.3 | 7.8 | 10.4 | 2.60 | – |
| learned: command history only | 0.743 | 0.1 | -2.19 | -6.4 | 1.0 | 0.19 | 4.9 | 3.9 | 1.0 | 0.5 | 2.96 | – |
| learned: decoder probs only | 0.855 | 0.2 | -1.90 | -6.0 | 3.3 | 0.11 | 43.5 | 40.2 | 5.9 | 4.8 | 2.59 | – |
| learned: probs + command (deployed) | 0.854 | 0.2 | -1.97 | -6.5 | 3.6 | 0.11 | 40.1 | 36.4 | 2.9 | 5.6 | 3.17 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S036.png)
