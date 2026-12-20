# Sim-in-the-loop jitter mitigation - S042

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.509; probsonly bal. acc 0.502; cmdonly bal. acc 0.484
- output: hard, threshold 0.6, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.836 | 114.2 | -2.46 | -16.9 | 55.8 | 0.75 | 74.5 | 18.7 | 9.8 | 23.5 | 1.25 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.789 | 22.2 | -2.29 | -10.7 | 49.4 | 0.80 | 62.2 | 12.9 | 11.7 | 15.5 | 1.53 | 0.0 |
| learned mitigator (this phase) | 0.673 | 11.9 | -2.11 | -8.0 | 51.3 | 0.88 | 57.6 | 6.3 | 7.8 | 7.3 | 1.00 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S042.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.837 | 151.5 | -2.45 | -17.6 | 55.8 | 0.75 | 74.5 | 18.7 | 9.8 | 23.5 | 1.25 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.789 | 29.4 | -2.29 | -10.9 | 49.6 | 0.80 | 62.5 | 12.9 | 11.2 | 15.5 | 1.52 | – |
| learned mitigator (this phase) | 0.672 | 15.7 | -2.11 | -8.1 | 51.3 | 0.88 | 57.6 | 6.3 | 7.8 | 7.3 | 1.00 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.836 | 122.9 | -2.46 | -16.9 | 55.8 | 0.75 | 74.5 | 18.7 | 9.8 | 23.5 | 1.25 | – |
| Butterworth command reducer only | 0.814 | 1.6 | -2.19 | -9.5 | 52.2 | 0.73 | 71.4 | 19.2 | 10.2 | 18.9 | 1.48 | – |
| learned: command history only | 0.725 | 0.2 | -1.92 | -7.3 | 17.8 | 0.77 | 22.2 | 4.4 | 2.4 | 3.9 | 2.80 | – |
| learned: decoder probs only | 0.765 | 0.3 | -2.02 | -7.2 | 50.3 | 0.82 | 61.2 | 10.9 | 9.3 | 6.5 | 1.68 | – |
| learned: probs + command (deployed) | 0.664 | 0.3 | -1.95 | -6.2 | 53.1 | 0.92 | 57.7 | 4.6 | 6.8 | 5.8 | 1.58 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S042.png)
