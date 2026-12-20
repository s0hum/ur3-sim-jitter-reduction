# Sim-in-the-loop jitter mitigation - S106

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.191; probsonly bal. acc 0.192; cmdonly bal. acc 0.197
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.000 | 146.0 | -3.12 | -17.7 | 20.1 | 0.30 | 61.3 | 41.2 | 14.5 | 30.8 | 0.32 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.931 | 25.9 | -2.79 | -12.6 | 16.9 | 0.31 | 50.6 | 33.7 | 17.7 | 18.1 | 1.00 | 0.0 |
| learned mitigator (this phase) | 0.702 | 0.7 | -1.54 | -13.1 | 0.0 | 0.00 | 0.3 | 0.3 | 0.5 | 0.2 | – | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S106.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.003 | 193.6 | -3.19 | -18.2 | 20.1 | 0.30 | 61.3 | 41.2 | 14.5 | 30.8 | 0.32 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.931 | 34.2 | -2.78 | -12.7 | 17.0 | 0.31 | 50.7 | 33.8 | 17.7 | 18.1 | 1.00 | – |
| learned mitigator (this phase) | 0.702 | 0.8 | -1.54 | -13.2 | 0.0 | 0.00 | 0.3 | 0.3 | 0.5 | 0.2 | – | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.001 | 157.1 | -3.12 | -17.6 | 20.1 | 0.30 | 61.3 | 41.2 | 14.5 | 30.8 | 0.32 | – |
| Butterworth command reducer only | 0.929 | 2.0 | -3.26 | -11.4 | 16.9 | 0.31 | 50.3 | 33.4 | 16.3 | 16.9 | 1.00 | – |
| learned: command history only | 0.699 | 0.3 | -1.48 | -inf | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.699 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: probs + command (deployed) | 0.701 | 0.7 | -1.52 | -12.9 | 0.0 | 0.00 | 0.5 | 0.5 | 0.0 | 0.0 | – | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S106.png)
