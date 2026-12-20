# Sim-in-the-loop jitter mitigation - S040

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.188; probsonly bal. acc 0.197; cmdonly bal. acc 0.234
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.003 | 142.8 | -2.52 | -17.4 | 14.5 | 0.30 | 54.2 | 39.7 | 9.3 | 28.9 | 1.31 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.938 | 28.1 | -2.19 | -12.6 | 15.2 | 0.32 | 52.3 | 37.0 | 13.7 | 14.5 | 1.38 | 0.0 |
| learned mitigator (this phase) | 0.761 | 17.9 | -3.02 | -14.6 | 0.0 | 0.00 | 3.8 | 3.8 | 7.8 | 2.2 | – | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S040.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.006 | 189.4 | -2.73 | -17.9 | 14.5 | 0.30 | 54.2 | 39.7 | 9.3 | 28.9 | 1.31 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.939 | 37.2 | -2.19 | -12.9 | 15.2 | 0.32 | 52.2 | 37.0 | 13.7 | 14.5 | 1.38 | – |
| learned mitigator (this phase) | 0.761 | 23.5 | -3.17 | -14.7 | 0.0 | 0.00 | 3.8 | 3.8 | 7.8 | 2.2 | – | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.003 | 153.7 | -2.53 | -17.3 | 14.5 | 0.30 | 54.2 | 39.7 | 9.3 | 28.8 | 1.31 | – |
| Butterworth command reducer only | 0.935 | 1.0 | -2.07 | -10.4 | 15.3 | 0.32 | 50.4 | 35.1 | 15.1 | 14.5 | 1.38 | – |
| learned: command history only | 1.195 | 10.0 | -2.59 | -14.1 | 22.1 | 0.23 | 96.5 | 74.4 | 24.4 | 38.1 | 0.09 | – |
| learned: decoder probs only | 0.893 | 3.7 | -2.89 | -12.3 | 7.7 | 0.20 | 31.7 | 23.9 | 8.8 | 1.7 | 1.74 | – |
| learned: probs + command (deployed) | 0.966 | 4.5 | -2.32 | -9.8 | 10.6 | 0.20 | 43.6 | 32.9 | 13.2 | 2.7 | 0.40 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S040.png)
