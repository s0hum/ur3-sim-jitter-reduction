# Sim-in-the-loop jitter mitigation - S026

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.502; probsonly bal. acc 0.516; cmdonly bal. acc 0.408
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.978 | 138.0 | -2.64 | -17.5 | 17.4 | 0.32 | 59.6 | 42.2 | 4.9 | 24.7 | 0.62 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.852 | 23.3 | -2.35 | -11.2 | 10.6 | 0.36 | 35.7 | 25.1 | 11.2 | 8.2 | 1.50 | 0.0 |
| learned mitigator (this phase) | 0.839 | 22.7 | -1.98 | -11.5 | 9.1 | 0.35 | 31.7 | 22.6 | 8.8 | 7.8 | 1.84 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S026.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.980 | 183.0 | -2.72 | -18.0 | 17.4 | 0.32 | 59.6 | 42.2 | 4.9 | 24.7 | 0.62 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.852 | 30.9 | -2.37 | -11.4 | 10.6 | 0.36 | 35.7 | 25.1 | 11.2 | 8.2 | 1.50 | – |
| learned mitigator (this phase) | 0.839 | 30.1 | -2.16 | -10.9 | 9.1 | 0.35 | 31.6 | 22.5 | 8.8 | 7.8 | 1.84 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.978 | 148.5 | -2.63 | -17.3 | 17.4 | 0.32 | 59.6 | 42.1 | 4.9 | 24.7 | 0.62 | – |
| Butterworth command reducer only | 0.870 | 0.5 | -2.07 | -10.0 | 11.3 | 0.33 | 40.2 | 29.0 | 9.8 | 9.5 | 1.38 | – |
| learned: command history only | 0.881 | 0.3 | -1.92 | -8.7 | 8.8 | 0.28 | 37.6 | 28.8 | 7.8 | 5.8 | 1.65 | – |
| learned: decoder probs only | 0.997 | 0.3 | -2.42 | -6.6 | 15.3 | 0.28 | 61.1 | 45.7 | 10.2 | 4.4 | 1.60 | – |
| learned: probs + command (deployed) | 0.995 | 0.3 | -2.38 | -7.2 | 15.8 | 0.30 | 61.0 | 45.2 | 10.7 | 7.3 | 1.70 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S026.png)
