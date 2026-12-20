# Sim-in-the-loop jitter mitigation - S058

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.309; probsonly bal. acc 0.320; cmdonly bal. acc 0.254
- output: hard, threshold 0.6, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.966 | 125.4 | -2.52 | -17.3 | 21.9 | 0.34 | 53.8 | 31.9 | 8.3 | 23.3 | 0.99 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.841 | 18.5 | -2.01 | -9.6 | 12.1 | 0.33 | 29.1 | 17.0 | 5.9 | 6.5 | 0.13 | 0.0 |
| learned mitigator (this phase) | 0.753 | 18.5 | -1.89 | -10.7 | 6.9 | 0.43 | 15.9 | 9.0 | 4.9 | 3.9 | 1.29 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S058.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.968 | 166.2 | -2.77 | -18.1 | 21.9 | 0.34 | 53.8 | 31.9 | 8.3 | 23.3 | 0.99 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.841 | 24.6 | -2.02 | -9.7 | 12.1 | 0.33 | 29.1 | 17.0 | 5.9 | 6.5 | 0.12 | – |
| learned mitigator (this phase) | 0.753 | 24.5 | -1.89 | -10.9 | 6.9 | 0.43 | 15.9 | 9.0 | 4.9 | 3.9 | 1.29 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.967 | 134.9 | -2.52 | -17.2 | 21.9 | 0.34 | 53.8 | 31.9 | 8.3 | 23.3 | 0.99 | – |
| Butterworth command reducer only | 0.874 | 0.4 | -1.98 | -8.9 | 16.1 | 0.34 | 38.3 | 22.1 | 11.2 | 11.2 | 2.02 | – |
| learned: command history only | 0.713 | 0.1 | -1.74 | -8.5 | 0.0 | 0.00 | 0.2 | 0.2 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.759 | 0.2 | -1.67 | -8.2 | 14.0 | 0.53 | 25.0 | 11.0 | 2.9 | 1.9 | 1.32 | – |
| learned: probs + command (deployed) | 0.818 | 0.3 | -1.87 | -8.7 | 17.6 | 0.45 | 37.4 | 19.9 | 5.4 | 3.9 | 1.42 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S058.png)
