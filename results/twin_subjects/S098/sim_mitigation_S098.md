# Sim-in-the-loop jitter mitigation - S098

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.270; probsonly bal. acc 0.240; cmdonly bal. acc 0.315
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.016 | 150.2 | -2.54 | -17.4 | 19.6 | 0.27 | 71.2 | 51.6 | 13.2 | 31.8 | 0.18 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.979 | 21.4 | -2.14 | -12.6 | 18.3 | 0.28 | 59.6 | 41.3 | 8.8 | 10.2 | 1.60 | 0.0 |
| learned mitigator (this phase) | 0.932 | 20.7 | -2.43 | -11.1 | 8.6 | 0.21 | 45.6 | 37.0 | 9.8 | 10.9 | 0.64 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S098.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.019 | 199.1 | -2.58 | -17.9 | 19.6 | 0.27 | 71.2 | 51.6 | 13.2 | 31.8 | 0.18 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.979 | 28.3 | -2.14 | -12.7 | 18.3 | 0.28 | 59.8 | 41.6 | 8.8 | 10.2 | 1.60 | – |
| learned mitigator (this phase) | 0.932 | 27.4 | -2.43 | -11.2 | 8.6 | 0.21 | 45.6 | 37.0 | 9.8 | 10.9 | 0.64 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.017 | 161.6 | -2.54 | -17.2 | 19.6 | 0.27 | 71.2 | 51.6 | 13.2 | 31.8 | 0.18 | – |
| Butterworth command reducer only | 0.947 | 2.1 | -2.50 | -11.7 | 17.2 | 0.29 | 57.7 | 40.6 | 16.1 | 19.4 | 0.29 | – |
| learned: command history only | 0.989 | 0.5 | -2.56 | -8.7 | 14.4 | 0.25 | 56.6 | 42.2 | 10.2 | 10.9 | 0.69 | – |
| learned: decoder probs only | 0.997 | 0.4 | -2.18 | -7.6 | 20.8 | 0.30 | 75.1 | 54.3 | 9.8 | 10.7 | 0.27 | – |
| learned: probs + command (deployed) | 0.974 | 0.5 | -2.24 | -9.0 | 12.8 | 0.26 | 57.6 | 44.8 | 11.2 | 10.7 | 0.67 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S098.png)
