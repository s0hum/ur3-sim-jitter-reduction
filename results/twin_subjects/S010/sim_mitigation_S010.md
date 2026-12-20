# Sim-in-the-loop jitter mitigation - S010

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.301; probsonly bal. acc 0.285; cmdonly bal. acc 0.295
- output: hard, threshold 0.5, low-pass 0.70 Hz (0.35 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.981 | 113.8 | -2.78 | -15.2 | 38.0 | 0.45 | 81.6 | 43.6 | 11.2 | 20.9 | 1.11 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.940 | 31.2 | -2.62 | -13.2 | 34.2 | 0.44 | 74.0 | 39.8 | 17.1 | 15.8 | 1.45 | 0.0 |
| learned mitigator (this phase) | 0.759 | 23.3 | -2.44 | -12.4 | 15.9 | 0.47 | 25.9 | 10.0 | 8.8 | 6.3 | 1.45 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S010.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.983 | 150.8 | -2.79 | -17.6 | 38.0 | 0.45 | 81.6 | 43.6 | 11.2 | 20.9 | 1.11 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.940 | 41.3 | -2.63 | -13.4 | 34.4 | 0.44 | 74.1 | 39.7 | 17.6 | 15.8 | 1.43 | – |
| learned mitigator (this phase) | 0.760 | 30.8 | -2.50 | -12.4 | 16.0 | 0.47 | 26.0 | 10.0 | 8.8 | 6.3 | 1.43 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.982 | 122.4 | -2.78 | -15.0 | 38.0 | 0.45 | 81.6 | 43.6 | 11.2 | 20.8 | 1.11 | – |
| Butterworth command reducer only | 0.965 | 2.7 | -2.57 | -11.5 | 35.9 | 0.44 | 78.5 | 42.6 | 19.0 | 19.4 | 1.38 | – |
| learned: command history only | 0.916 | 1.3 | -2.59 | -9.5 | 26.5 | 0.43 | 59.5 | 33.0 | 12.2 | 11.9 | 1.68 | – |
| learned: decoder probs only | 0.954 | 1.1 | -2.37 | -9.5 | 30.3 | 0.39 | 74.2 | 44.0 | 14.1 | 9.7 | 1.06 | – |
| learned: probs + command (deployed) | 1.009 | 1.3 | -2.24 | -5.9 | 27.0 | 0.34 | 77.3 | 50.2 | 11.2 | 7.3 | 0.85 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S010.png)
