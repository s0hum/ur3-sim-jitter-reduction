# Sim-in-the-loop jitter mitigation - S061

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.181; probsonly bal. acc 0.186; cmdonly bal. acc 0.207
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.946 | 134.0 | -2.62 | -17.8 | 20.3 | 0.35 | 61.3 | 41.1 | 9.3 | 32.0 | 2.01 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.909 | 23.8 | -2.16 | -12.1 | 15.6 | 0.35 | 49.4 | 33.8 | 10.3 | 16.5 | 2.38 | 0.0 |
| learned mitigator (this phase) | 0.761 | 8.6 | -2.28 | -12.8 | 14.3 | 0.43 | 32.6 | 18.3 | 5.1 | 12.6 | 1.51 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S061.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.948 | 177.7 | -2.63 | -18.1 | 20.3 | 0.35 | 61.3 | 41.1 | 9.3 | 32.0 | 2.01 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.909 | 31.5 | -2.16 | -12.2 | 15.8 | 0.35 | 49.8 | 34.0 | 9.3 | 16.5 | 2.36 | – |
| learned mitigator (this phase) | 0.761 | 10.2 | -2.29 | -12.8 | 14.3 | 0.43 | 32.6 | 18.3 | 5.1 | 12.6 | 1.50 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.946 | 144.2 | -2.62 | -17.8 | 20.3 | 0.35 | 61.3 | 41.1 | 9.3 | 32.0 | 2.01 | – |
| Butterworth command reducer only | 0.888 | 1.9 | -2.08 | -10.8 | 16.5 | 0.34 | 51.9 | 35.4 | 14.9 | 20.3 | 2.21 | – |
| learned: command history only | 1.050 | 8.9 | -2.64 | -13.5 | 30.9 | 0.36 | 86.7 | 55.8 | 16.8 | 36.5 | 1.58 | – |
| learned: decoder probs only | 0.735 | 4.8 | -1.86 | -12.4 | 9.9 | 0.41 | 24.1 | 14.2 | 2.3 | 9.3 | 1.45 | – |
| learned: probs + command (deployed) | 0.776 | 5.4 | -2.28 | -12.4 | 12.8 | 0.37 | 34.2 | 21.5 | 4.7 | 11.5 | 1.35 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S061.png)
