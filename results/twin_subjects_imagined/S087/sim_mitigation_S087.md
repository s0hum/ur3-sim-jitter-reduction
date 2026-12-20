# Sim-in-the-loop jitter mitigation - S087

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.191; probsonly bal. acc 0.196; cmdonly bal. acc 0.199
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.053 | 140.9 | -2.96 | -17.5 | 22.4 | 0.33 | 67.2 | 44.9 | 9.3 | 31.8 | 0.57 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.906 | 27.9 | -2.10 | -10.4 | 19.1 | 0.40 | 45.6 | 26.5 | 5.4 | 7.5 | 1.94 | 0.0 |
| learned mitigator (this phase) | 0.874 | 5.2 | -2.35 | -12.2 | 1.3 | 0.06 | 22.8 | 21.5 | 14.1 | 8.0 | 1.46 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S087.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.056 | 186.7 | -2.96 | -18.0 | 22.4 | 0.33 | 67.2 | 44.9 | 9.3 | 31.8 | 0.57 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.907 | 37.0 | -2.11 | -10.6 | 19.1 | 0.40 | 45.6 | 26.5 | 5.4 | 7.5 | 1.94 | – |
| learned mitigator (this phase) | 0.874 | 5.4 | -2.36 | -12.2 | 1.3 | 0.06 | 22.8 | 21.5 | 14.1 | 8.0 | 1.46 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.054 | 151.5 | -2.97 | -17.4 | 22.4 | 0.33 | 67.2 | 44.9 | 9.3 | 31.8 | 0.57 | – |
| Butterworth command reducer only | 0.962 | 0.5 | -2.36 | -8.8 | 18.6 | 0.29 | 60.5 | 41.8 | 10.7 | 16.5 | 1.12 | – |
| learned: command history only | 0.714 | 1.4 | -1.49 | -12.6 | 0.7 | 0.50 | 1.2 | 0.5 | 1.0 | 0.0 | 1.22 | – |
| learned: decoder probs only | 0.821 | 3.3 | -2.00 | -12.3 | 0.7 | 0.05 | 12.1 | 11.4 | 5.9 | 3.4 | 0.00 | – |
| learned: probs + command (deployed) | 0.840 | 5.8 | -2.18 | -13.2 | 4.8 | 0.21 | 22.5 | 17.7 | 14.1 | 10.2 | 1.42 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S087.png)
