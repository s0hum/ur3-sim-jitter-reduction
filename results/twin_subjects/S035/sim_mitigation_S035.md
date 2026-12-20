# Sim-in-the-loop jitter mitigation - S035

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.473; probsonly bal. acc 0.502; cmdonly bal. acc 0.470
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.844 | 102.8 | -2.82 | -17.5 | 24.9 | 0.50 | 50.0 | 25.0 | 14.0 | 16.5 | 1.44 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.790 | 25.3 | -2.09 | -12.2 | 20.4 | 0.51 | 40.8 | 20.4 | 11.7 | 11.7 | 1.95 | 0.0 |
| learned mitigator (this phase) | 0.659 | 10.9 | -2.03 | -8.9 | 50.7 | 0.81 | 62.6 | 11.9 | 7.5 | 8.4 | 0.49 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S035.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.845 | 136.3 | -2.92 | -18.1 | 24.9 | 0.50 | 50.0 | 25.0 | 14.0 | 16.5 | 1.44 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.790 | 33.6 | -2.07 | -12.2 | 20.5 | 0.51 | 41.0 | 20.6 | 10.7 | 11.7 | 1.94 | – |
| learned mitigator (this phase) | 0.659 | 14.4 | -2.03 | -9.0 | 50.7 | 0.80 | 62.6 | 12.0 | 7.5 | 8.4 | 0.49 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.844 | 110.6 | -2.83 | -17.5 | 24.9 | 0.50 | 50.0 | 25.0 | 14.0 | 16.5 | 1.44 | – |
| Butterworth command reducer only | 0.810 | 1.5 | -2.09 | -10.1 | 23.4 | 0.50 | 47.1 | 23.7 | 12.1 | 12.6 | 1.39 | – |
| learned: command history only | 0.688 | 0.1 | -2.18 | -6.0 | 13.3 | 0.61 | 20.9 | 7.6 | 3.7 | 3.8 | 1.07 | – |
| learned: decoder probs only | 0.634 | 0.2 | -2.02 | -6.0 | 49.8 | 0.84 | 59.1 | 9.3 | 5.6 | 7.4 | 0.66 | – |
| learned: probs + command (deployed) | 0.647 | 0.2 | -1.90 | -6.4 | 50.4 | 0.83 | 60.6 | 10.2 | 7.0 | 8.3 | 0.65 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S035.png)
