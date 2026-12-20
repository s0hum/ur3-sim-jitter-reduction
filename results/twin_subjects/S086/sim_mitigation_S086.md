# Sim-in-the-loop jitter mitigation - S086

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.287; probsonly bal. acc 0.284; cmdonly bal. acc 0.256
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.937 | 127.6 | -2.63 | -17.6 | 21.3 | 0.34 | 62.6 | 41.3 | 9.8 | 25.1 | 1.44 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.894 | 30.4 | -2.34 | -14.2 | 17.3 | 0.35 | 50.4 | 33.1 | 11.2 | 17.7 | 1.90 | 0.0 |
| learned mitigator (this phase) | 0.863 | 24.1 | -2.14 | -12.0 | 24.1 | 0.38 | 63.9 | 39.7 | 8.9 | 12.2 | 0.90 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S086.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.940 | 169.2 | -2.70 | -17.9 | 21.3 | 0.34 | 62.6 | 41.3 | 9.8 | 25.1 | 1.44 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.894 | 40.2 | -2.34 | -14.5 | 17.6 | 0.35 | 50.9 | 33.3 | 10.3 | 17.7 | 1.88 | – |
| learned mitigator (this phase) | 0.863 | 32.0 | -2.14 | -12.1 | 24.2 | 0.38 | 63.9 | 39.7 | 9.3 | 12.4 | 0.89 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.938 | 137.3 | -2.64 | -17.6 | 21.3 | 0.34 | 62.6 | 41.3 | 9.8 | 25.0 | 1.44 | – |
| Butterworth command reducer only | 0.890 | 1.8 | -2.19 | -11.3 | 17.5 | 0.35 | 50.6 | 33.1 | 10.3 | 17.7 | 1.89 | – |
| learned: command history only | 0.833 | 0.5 | -1.85 | -7.9 | 16.5 | 0.35 | 45.7 | 29.2 | 7.9 | 11.0 | 2.61 | – |
| learned: decoder probs only | 0.942 | 0.4 | -2.10 | -9.1 | 27.9 | 0.36 | 75.9 | 48.0 | 9.3 | 12.2 | 1.81 | – |
| learned: probs + command (deployed) | 0.916 | 0.5 | -2.11 | -9.5 | 30.1 | 0.37 | 77.4 | 47.3 | 8.4 | 12.4 | 1.07 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S086.png)
