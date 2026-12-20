# Sim-in-the-loop jitter mitigation - S068

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.441; probsonly bal. acc 0.461; cmdonly bal. acc 0.389
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.896 | 122.7 | -2.84 | -17.8 | 15.3 | 0.38 | 41.0 | 25.7 | 6.8 | 23.5 | 0.86 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.816 | 17.6 | -1.85 | -9.7 | 12.8 | 0.52 | 21.8 | 9.0 | 5.9 | 6.1 | 1.62 | 0.0 |
| learned mitigator (this phase) | 0.792 | 17.6 | -1.89 | -10.0 | 11.9 | 0.54 | 22.1 | 10.2 | 4.9 | 4.1 | 1.24 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S068.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.899 | 162.7 | -2.87 | -18.4 | 15.3 | 0.38 | 41.0 | 25.7 | 6.8 | 23.5 | 0.86 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.816 | 23.3 | -1.85 | -9.7 | 12.8 | 0.51 | 22.0 | 9.1 | 5.9 | 6.1 | 1.61 | – |
| learned mitigator (this phase) | 0.792 | 23.3 | -1.96 | -9.9 | 11.9 | 0.54 | 22.1 | 10.2 | 4.9 | 4.1 | 1.23 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.897 | 132.0 | -2.84 | -17.8 | 15.3 | 0.38 | 41.0 | 25.7 | 6.8 | 23.5 | 0.86 | – |
| Butterworth command reducer only | 0.835 | 1.7 | -2.14 | -10.2 | 12.1 | 0.37 | 30.5 | 18.4 | 7.8 | 10.2 | 1.02 | – |
| learned: command history only | 0.803 | 0.3 | -2.11 | -8.2 | 10.6 | 0.44 | 20.5 | 9.9 | 7.3 | 6.1 | 1.88 | – |
| learned: decoder probs only | 0.908 | 0.2 | -2.32 | -4.5 | 20.7 | 0.57 | 39.7 | 19.0 | 4.9 | 4.1 | 0.51 | – |
| learned: probs + command (deployed) | 0.926 | 0.3 | -1.93 | -4.0 | 23.9 | 0.53 | 46.2 | 22.3 | 6.3 | 4.4 | 0.58 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S068.png)
