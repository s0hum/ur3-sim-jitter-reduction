# Sim-in-the-loop jitter mitigation - S084

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.175; probsonly bal. acc 0.182; cmdonly bal. acc 0.205
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.017 | 139.0 | -2.64 | -17.4 | 26.9 | 0.36 | 71.9 | 45.0 | 13.2 | 32.7 | 0.88 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.990 | 21.4 | -2.22 | -10.4 | 23.2 | 0.36 | 61.6 | 38.4 | 7.8 | 12.6 | 1.94 | 0.0 |
| learned mitigator (this phase) | 0.809 | 17.0 | -2.82 | -13.6 | 7.8 | 0.36 | 24.5 | 16.7 | 12.2 | 8.5 | 2.07 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S084.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.020 | 184.2 | -2.70 | -18.3 | 26.9 | 0.36 | 71.9 | 45.0 | 13.2 | 32.7 | 0.88 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.990 | 28.3 | -2.22 | -10.4 | 23.2 | 0.36 | 61.6 | 38.4 | 7.8 | 12.6 | 1.94 | – |
| learned mitigator (this phase) | 0.809 | 22.1 | -2.84 | -13.6 | 7.8 | 0.36 | 24.5 | 16.7 | 12.2 | 8.5 | 2.06 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.018 | 149.5 | -2.63 | -17.2 | 27.0 | 0.36 | 72.0 | 45.0 | 13.2 | 32.7 | 0.88 | – |
| Butterworth command reducer only | 0.943 | 1.1 | -2.29 | -10.0 | 22.5 | 0.36 | 61.5 | 39.0 | 15.6 | 18.4 | 1.34 | – |
| learned: command history only | 1.192 | 10.3 | -2.56 | -9.8 | 20.5 | 0.23 | 89.2 | 68.7 | 19.5 | 44.4 | 0.97 | – |
| learned: decoder probs only | 0.876 | 5.6 | -2.33 | -12.8 | 6.2 | 0.25 | 35.6 | 29.5 | 11.2 | 8.0 | 1.67 | – |
| learned: probs + command (deployed) | 0.850 | 5.7 | -2.68 | -12.8 | 6.4 | 0.23 | 32.3 | 25.9 | 14.1 | 8.7 | 1.58 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S084.png)
