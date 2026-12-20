# Sim-in-the-loop jitter mitigation - S044

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.183; probsonly bal. acc 0.185; cmdonly bal. acc 0.192
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.997 | 126.2 | -3.12 | -17.6 | 30.0 | 0.45 | 68.4 | 38.4 | 12.7 | 26.2 | 0.94 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.957 | 28.0 | -2.32 | -12.9 | 25.8 | 0.45 | 58.8 | 33.0 | 12.7 | 14.5 | 0.64 | 0.0 |
| learned mitigator (this phase) | 0.805 | 15.8 | -3.19 | -13.5 | 12.5 | 0.46 | 28.0 | 15.5 | 8.8 | 8.7 | 1.24 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S044.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.999 | 167.3 | -3.14 | -18.1 | 30.0 | 0.45 | 68.4 | 38.4 | 12.7 | 26.2 | 0.94 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.957 | 37.1 | -2.32 | -13.1 | 25.9 | 0.45 | 59.0 | 33.1 | 12.2 | 14.5 | 0.62 | – |
| learned mitigator (this phase) | 0.805 | 20.5 | -3.20 | -13.6 | 12.5 | 0.46 | 28.0 | 15.5 | 8.8 | 8.7 | 1.23 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.998 | 135.7 | -3.12 | -17.6 | 30.1 | 0.45 | 68.5 | 38.4 | 12.7 | 26.2 | 0.94 | – |
| Butterworth command reducer only | 0.956 | 1.8 | -2.43 | -10.7 | 27.6 | 0.45 | 63.1 | 35.4 | 15.6 | 17.7 | 1.04 | – |
| learned: command history only | 0.709 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.822 | 4.5 | -2.12 | -12.6 | 11.3 | 0.39 | 28.6 | 17.3 | 5.4 | 7.5 | 1.07 | – |
| learned: probs + command (deployed) | 0.816 | 5.9 | -2.46 | -12.9 | 16.0 | 0.42 | 36.0 | 20.0 | 9.3 | 11.6 | 1.79 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S044.png)
