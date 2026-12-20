# Sim-in-the-loop jitter mitigation - S056

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.254; probsonly bal. acc 0.258; cmdonly bal. acc 0.296
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.038 | 135.8 | -2.48 | -16.9 | 22.9 | 0.26 | 87.0 | 64.1 | 8.8 | 32.2 | 0.99 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.985 | 22.1 | -2.52 | -13.0 | 18.3 | 0.25 | 70.9 | 52.6 | 16.6 | 23.5 | 1.19 | 0.0 |
| learned mitigator (this phase) | 0.995 | 31.7 | -2.88 | -15.0 | 20.1 | 0.28 | 71.2 | 51.1 | 23.9 | 31.5 | 0.62 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S056.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.040 | 180.1 | -2.46 | -17.6 | 22.9 | 0.26 | 87.0 | 64.1 | 8.8 | 32.2 | 0.99 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.985 | 29.1 | -2.52 | -13.2 | 18.3 | 0.25 | 71.0 | 52.7 | 17.1 | 23.5 | 1.18 | – |
| learned mitigator (this phase) | 0.996 | 41.4 | -2.89 | -15.3 | 20.1 | 0.28 | 71.2 | 51.1 | 23.4 | 31.5 | 0.62 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.038 | 146.1 | -2.48 | -16.7 | 23.0 | 0.26 | 87.0 | 64.1 | 8.8 | 32.2 | 0.99 | – |
| Butterworth command reducer only | 1.005 | 3.2 | -2.48 | -12.6 | 21.0 | 0.25 | 80.2 | 59.2 | 15.1 | 31.3 | 1.28 | – |
| learned: command history only | 1.157 | 8.9 | -2.66 | -14.3 | 15.3 | 0.17 | 92.1 | 76.8 | 16.6 | 30.8 | 0.74 | – |
| learned: decoder probs only | 1.068 | 8.5 | -2.63 | -13.7 | 24.8 | 0.28 | 88.7 | 63.9 | 18.5 | 28.8 | 0.62 | – |
| learned: probs + command (deployed) | 1.036 | 9.0 | -2.75 | -13.9 | 22.6 | 0.28 | 80.7 | 58.1 | 22.4 | 31.5 | 0.52 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S056.png)
