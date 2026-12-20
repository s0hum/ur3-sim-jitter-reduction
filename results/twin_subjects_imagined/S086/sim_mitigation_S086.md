# Sim-in-the-loop jitter mitigation - S086

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.214; probsonly bal. acc 0.197; cmdonly bal. acc 0.236
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.937 | 128.4 | -2.89 | -17.5 | 30.7 | 0.41 | 68.1 | 37.4 | 17.7 | 23.9 | 1.31 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.943 | 31.0 | -2.17 | -11.4 | 22.9 | 0.39 | 60.8 | 37.9 | 5.1 | 8.8 | 1.96 | 0.0 |
| learned mitigator (this phase) | 0.886 | 34.2 | -3.43 | -14.7 | 18.6 | 0.48 | 38.6 | 20.0 | 21.0 | 16.9 | 0.99 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S086.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.939 | 170.1 | -2.88 | -17.9 | 30.7 | 0.41 | 68.1 | 37.4 | 17.7 | 23.9 | 1.31 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.943 | 41.1 | -2.17 | -11.5 | 22.9 | 0.39 | 60.8 | 37.9 | 5.1 | 8.8 | 1.96 | – |
| learned mitigator (this phase) | 0.886 | 44.8 | -3.43 | -15.0 | 18.6 | 0.48 | 38.6 | 19.9 | 21.0 | 16.9 | 0.98 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.938 | 138.1 | -2.90 | -17.4 | 30.7 | 0.41 | 68.1 | 37.4 | 17.7 | 23.9 | 1.31 | – |
| Butterworth command reducer only | 0.883 | 1.0 | -2.27 | -11.0 | 26.7 | 0.40 | 61.0 | 34.2 | 15.9 | 14.3 | 1.16 | – |
| learned: command history only | 0.969 | 9.2 | -2.68 | -14.1 | 28.6 | 0.37 | 73.1 | 44.5 | 31.3 | 26.0 | 1.15 | – |
| learned: decoder probs only | 1.103 | 7.9 | -2.54 | -6.7 | 34.6 | 0.36 | 95.9 | 61.3 | 14.9 | 15.3 | 0.57 | – |
| learned: probs + command (deployed) | 1.074 | 9.3 | -2.66 | -12.4 | 40.0 | 0.44 | 91.7 | 51.7 | 20.5 | 23.1 | 1.34 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S086.png)
