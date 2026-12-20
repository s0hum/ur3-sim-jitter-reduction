# Sim-in-the-loop jitter mitigation - S069

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.202; probsonly bal. acc 0.194; cmdonly bal. acc 0.219
- output: hard, threshold 0.3, low-pass 1.00 Hz (0.5 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.997 | 117.7 | -2.62 | -17.4 | 17.5 | 0.33 | 51.8 | 34.4 | 9.8 | 22.5 | 2.25 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.983 | 28.5 | -2.56 | -13.5 | 14.1 | 0.30 | 45.4 | 31.3 | 14.6 | 16.2 | 2.46 | 0.0 |
| learned mitigator (this phase) | 0.847 | 23.6 | -2.47 | -13.1 | 23.1 | 0.45 | 50.6 | 27.4 | 10.2 | 12.1 | 2.03 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S069.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.999 | 156.0 | -2.79 | -18.1 | 17.5 | 0.33 | 51.8 | 34.4 | 9.8 | 22.5 | 2.25 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.983 | 37.8 | -2.56 | -13.7 | 14.2 | 0.30 | 45.6 | 31.4 | 14.6 | 16.2 | 2.46 | – |
| learned mitigator (this phase) | 0.847 | 31.2 | -2.47 | -13.4 | 23.2 | 0.46 | 50.7 | 27.5 | 9.8 | 12.1 | 2.02 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.998 | 126.6 | -2.63 | -17.4 | 17.5 | 0.33 | 51.8 | 34.4 | 9.8 | 22.5 | 2.25 | – |
| Butterworth command reducer only | 0.977 | 2.8 | -2.57 | -12.2 | 14.4 | 0.31 | 46.2 | 31.7 | 16.6 | 18.9 | 2.44 | – |
| learned: command history only | 0.839 | 3.1 | -2.09 | -11.4 | 11.7 | 0.32 | 36.6 | 24.9 | 21.0 | 19.9 | 2.08 | – |
| learned: decoder probs only | 1.087 | 2.4 | -2.36 | -5.2 | 26.4 | 0.30 | 85.4 | 59.0 | 13.2 | 13.6 | 1.68 | – |
| learned: probs + command (deployed) | 1.081 | 2.7 | -2.39 | -10.5 | 26.2 | 0.30 | 85.3 | 59.1 | 12.7 | 16.0 | 1.44 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S069.png)
