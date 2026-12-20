# Sim-in-the-loop jitter mitigation - S093

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.315; probsonly bal. acc 0.309; cmdonly bal. acc 0.406
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.906 | 104.6 | -2.88 | -17.0 | 33.0 | 0.51 | 62.6 | 29.6 | 11.7 | 18.4 | 0.88 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.879 | 32.9 | -2.45 | -13.2 | 29.6 | 0.48 | 58.1 | 28.5 | 12.7 | 13.8 | 1.34 | 0.0 |
| learned mitigator (this phase) | 0.964 | 38.6 | -3.19 | -15.2 | 29.1 | 0.42 | 68.7 | 39.6 | 18.5 | 24.2 | 0.89 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S093.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.908 | 138.7 | -3.02 | -17.8 | 33.0 | 0.51 | 62.6 | 29.6 | 11.7 | 18.4 | 0.88 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.879 | 43.6 | -2.45 | -13.5 | 29.6 | 0.48 | 58.1 | 28.6 | 12.7 | 13.8 | 1.34 | – |
| learned mitigator (this phase) | 0.964 | 50.8 | -3.18 | -15.5 | 29.1 | 0.42 | 68.8 | 39.7 | 18.5 | 24.5 | 0.89 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.906 | 112.6 | -2.87 | -17.0 | 33.0 | 0.51 | 62.6 | 29.6 | 11.7 | 18.4 | 0.88 | – |
| Butterworth command reducer only | 0.865 | 0.9 | -2.43 | -9.5 | 30.8 | 0.51 | 58.5 | 27.7 | 12.7 | 12.8 | 1.29 | – |
| learned: command history only | 0.962 | 9.1 | -2.93 | -13.9 | 32.5 | 0.44 | 73.0 | 40.4 | 20.5 | 33.5 | 0.78 | – |
| learned: decoder probs only | 1.028 | 7.4 | -2.52 | -7.7 | 46.2 | 0.47 | 98.6 | 52.4 | 13.2 | 23.0 | 0.72 | – |
| learned: probs + command (deployed) | 1.026 | 8.4 | -2.54 | -11.5 | 46.3 | 0.47 | 97.8 | 51.5 | 16.6 | 27.9 | 0.34 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S093.png)
