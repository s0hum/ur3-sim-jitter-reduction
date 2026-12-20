# Sim-in-the-loop jitter mitigation - S018

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.377; probsonly bal. acc 0.390; cmdonly bal. acc 0.271
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.986 | 129.6 | -2.94 | -17.9 | 8.3 | 0.22 | 52.6 | 44.3 | 13.2 | 20.6 | 2.43 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.866 | 24.0 | -2.15 | -10.4 | 1.8 | 0.29 | 25.6 | 23.8 | 6.8 | 5.3 | 2.46 | 0.0 |
| learned mitigator (this phase) | 0.887 | 16.4 | -2.35 | -11.6 | 1.5 | 0.12 | 26.5 | 25.0 | 9.3 | 8.0 | 3.05 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S018.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.989 | 171.8 | -3.07 | -18.4 | 8.3 | 0.22 | 52.6 | 44.3 | 13.2 | 20.6 | 2.43 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.867 | 31.9 | -2.16 | -10.6 | 1.8 | 0.29 | 25.6 | 23.8 | 6.8 | 5.3 | 2.46 | – |
| learned mitigator (this phase) | 0.887 | 21.7 | -2.40 | -11.6 | 1.5 | 0.11 | 26.5 | 25.0 | 9.3 | 8.0 | 3.05 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.987 | 139.4 | -2.95 | -17.9 | 8.3 | 0.22 | 52.6 | 44.3 | 13.2 | 20.6 | 2.43 | – |
| Butterworth command reducer only | 0.916 | 0.8 | -2.14 | -10.2 | 6.9 | 0.28 | 41.1 | 34.2 | 11.7 | 12.1 | 2.21 | – |
| learned: command history only | 0.902 | 0.6 | -2.23 | -10.3 | 5.5 | 0.22 | 41.2 | 35.7 | 14.6 | 12.1 | 2.84 | – |
| learned: decoder probs only | 0.935 | 0.5 | -2.15 | -10.2 | 10.7 | 0.30 | 50.2 | 39.5 | 14.1 | 9.7 | 1.73 | – |
| learned: probs + command (deployed) | 0.919 | 0.5 | -2.17 | -9.9 | 6.5 | 0.25 | 39.9 | 33.5 | 10.2 | 10.2 | 3.23 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S018.png)
