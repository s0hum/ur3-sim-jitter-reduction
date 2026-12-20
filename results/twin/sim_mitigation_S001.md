# Sim-in-the-loop jitter mitigation - S001

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them), seeded jitter injected, jitter seeds [0, 1, 2]. Values are mean ± sd across seeds (each seed = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 10 logged twin sessions (training runs [1, 3, 5, 7, 9], seeds [0, 1], each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 20 ms, tau 50 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.395; probsonly bal. acc 0.378; cmdonly bal. acc 0.289
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| jittered (no mitigation) | 0.853 ± 0.005 | 72.3 ± 0.1 | -3.14 ± 0.08 | -17.0 ± 0.1 | 17.2 ± 0.5 | 25.0 ± 0.3 | 23.5 ± 0.9 | 23.5 ± 0.3 | 2.27 ± 0.08 |
| Butterworth reducer + decision filter (Phase 5) | 0.809 ± 0.005 | 16.0 ± 0.1 | -2.48 ± 0.06 | -14.1 ± 0.1 | 14.7 ± 0.2 | 20.9 ± 0.5 | 9.5 ± 0.4 | 10.0 ± 0.4 | 2.72 ± 0.02 |
| learned mitigator (this phase) | 0.775 ± 0.001 | 16.0 ± 0.1 | -2.41 ± 0.17 | -14.7 ± 0.1 | 23.2 ± 0.3 | 22.0 ± 1.1 | 7.5 ± 1.0 | 8.6 ± 0.2 | 1.42 ± 0.18 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S001.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| clean decoder (no jitter, no filter) | 0.847 ± 0.002 | 137.7 ± 0.0 | -3.18 ± 0.46 | -17.9 ± 0.0 | 17.1 ± 0.3 | 24.3 ± 0.0 | 13.1 ± 0.7 | 17.0 ± 0.3 | 2.37 |
| jittered (no mitigation) | 0.887 ± 0.004 | 303.4 ± 0.6 | -3.23 ± 0.02 | -18.9 ± 0.1 | 17.5 ± 0.5 | 25.6 ± 0.2 | 17.3 ± 1.1 | 23.9 ± 0.2 | 2.27 ± 0.10 |
| Butterworth reducer + decision filter (Phase 5) | 0.808 ± 0.005 | 1.4 ± 0.0 | -2.33 ± 0.06 | -10.3 ± 0.0 | 15.2 ± 0.1 | 21.0 ± 0.6 | 9.7 ± 0.6 | 10.1 ± 0.5 | 2.66 ± 0.02 |
| learned mitigator (this phase) | 0.773 ± 0.001 | 0.3 ± 0.0 | -2.16 ± 0.12 | -7.9 ± 0.1 | 23.4 ± 0.3 | 21.9 ± 1.1 | 7.2 ± 0.6 | 8.6 ± 0.2 | 1.35 ± 0.18 |

## B. Offline replay of the logged jittered test sessions (ablations)

Each stage replayed on the identical logged jitter, then passed through the arm response fitted on these sessions (delay 20 ms, tau 50 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|
| jittered (no mitigation) | 0.853 ± 0.004 | 75.1 ± 0.1 | -3.14 ± 0.08 | -17.0 ± 0.1 | 17.2 ± 0.5 | 25.0 ± 0.3 | 23.5 ± 0.9 | 23.5 ± 0.3 | 2.27 ± 0.08 |
| Butterworth command reducer only | 0.815 ± 0.004 | 1.5 ± 0.0 | -2.31 ± 0.10 | -10.3 ± 0.0 | 14.4 ± 0.4 | 22.2 ± 0.5 | 11.7 ± 0.4 | 11.5 ± 0.4 | 2.66 ± 0.10 |
| learned: command history only | 0.719 ± 0.001 | 0.2 ± 0.0 | -1.92 ± 0.07 | -7.9 ± 0.0 | 3.5 ± 0.3 | 6.2 ± 0.6 | 3.4 ± 0.2 | 1.4 ± 0.1 | 2.92 ± 0.35 |
| learned: decoder probs only | 0.808 ± 0.000 | 0.3 | -2.31 | -8.4 | 27.7 | 24.3 | 9.8 | 8.6 | 1.15 |
| learned: probs + command (deployed) | 0.784 ± 0.003 | 0.3 ± 0.0 | -2.15 ± 0.11 | -8.2 ± 0.0 | 20.7 ± 0.8 | 25.2 ± 0.5 | 7.3 ± 0.8 | 8.4 ± 0.2 | 1.97 ± 0.18 |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S001.png)
