# Sim-in-the-loop jitter mitigation - S050

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.244; probsonly bal. acc 0.262; cmdonly bal. acc 0.238
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.953 | 138.0 | -2.74 | -17.6 | 21.2 | 0.38 | 55.7 | 34.5 | 5.4 | 26.9 | 2.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.903 | 24.0 | -2.21 | -13.2 | 19.0 | 0.41 | 44.1 | 25.1 | 9.8 | 15.5 | 2.18 | 0.0 |
| learned mitigator (this phase) | 0.870 | 24.8 | -2.51 | -14.7 | 15.6 | 0.37 | 41.0 | 25.4 | 6.8 | 10.4 | 1.73 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S050.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.955 | 183.0 | -2.87 | -17.9 | 21.2 | 0.38 | 55.7 | 34.5 | 5.4 | 26.9 | 2.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.903 | 31.7 | -2.22 | -13.4 | 19.1 | 0.41 | 44.4 | 25.3 | 9.8 | 15.5 | 2.16 | – |
| learned mitigator (this phase) | 0.870 | 32.3 | -2.51 | -14.9 | 15.6 | 0.37 | 41.0 | 25.4 | 6.8 | 10.4 | 1.73 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.953 | 148.5 | -2.74 | -17.5 | 21.2 | 0.38 | 55.7 | 34.5 | 5.4 | 26.9 | 2.00 | – |
| Butterworth command reducer only | 0.902 | 3.4 | -2.53 | -12.9 | 17.5 | 0.40 | 44.2 | 26.6 | 11.7 | 20.1 | 2.24 | – |
| learned: command history only | 1.104 | 9.2 | -2.83 | -13.3 | 27.9 | 0.33 | 85.8 | 57.9 | 23.9 | 32.2 | 0.87 | – |
| learned: decoder probs only | 0.913 | 7.2 | -2.26 | -13.4 | 18.6 | 0.32 | 55.3 | 36.7 | 4.9 | 12.1 | 1.68 | – |
| learned: probs + command (deployed) | 0.912 | 7.2 | -2.36 | -13.4 | 22.8 | 0.37 | 61.8 | 39.0 | 9.8 | 9.2 | 1.51 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S050.png)
