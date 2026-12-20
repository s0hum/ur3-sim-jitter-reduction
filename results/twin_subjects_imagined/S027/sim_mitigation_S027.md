# Sim-in-the-loop jitter mitigation - S027

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.146; probsonly bal. acc 0.158; cmdonly bal. acc 0.194
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.023 | 140.0 | -2.71 | -17.7 | 20.4 | 0.34 | 59.0 | 38.7 | 18.0 | 26.9 | 0.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.957 | 25.0 | -1.93 | -9.9 | 15.4 | 0.35 | 45.9 | 30.5 | 4.9 | 7.5 | 1.69 | 0.0 |
| learned mitigator (this phase) | 0.770 | 21.8 | -2.43 | -13.6 | 5.4 | 0.28 | 18.4 | 13.0 | 6.8 | 6.3 | 0.89 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S027.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.026 | 185.6 | -2.71 | -18.2 | 20.4 | 0.34 | 59.0 | 38.7 | 18.0 | 26.9 | 0.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.957 | 33.1 | -1.94 | -10.1 | 15.4 | 0.35 | 45.9 | 30.5 | 4.9 | 7.5 | 1.69 | – |
| learned mitigator (this phase) | 0.771 | 28.7 | -2.44 | -13.9 | 5.4 | 0.28 | 18.4 | 13.0 | 6.8 | 6.3 | 0.89 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.024 | 150.6 | -2.71 | -17.7 | 20.4 | 0.34 | 59.0 | 38.7 | 18.0 | 26.9 | 0.75 | – |
| Butterworth command reducer only | 0.919 | 0.4 | -2.35 | -9.3 | 19.2 | 0.36 | 52.3 | 33.1 | 14.6 | 12.1 | 1.10 | – |
| learned: command history only | 0.749 | 1.9 | -1.60 | -12.9 | 0.0 | 0.01 | 5.7 | 5.7 | 2.0 | 0.0 | 0.00 | – |
| learned: decoder probs only | 0.841 | 4.5 | -1.97 | -12.6 | 5.7 | 0.23 | 24.6 | 18.9 | 6.8 | 5.6 | 1.82 | – |
| learned: probs + command (deployed) | 0.940 | 5.8 | -2.30 | -12.8 | 8.8 | 0.20 | 44.7 | 35.9 | 14.1 | 11.6 | 1.41 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S027.png)
