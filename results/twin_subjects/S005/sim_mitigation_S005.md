# Sim-in-the-loop jitter mitigation - S005

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.414; probsonly bal. acc 0.406; cmdonly bal. acc 0.358
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.893 | 113.9 | -2.58 | -17.5 | 27.2 | 0.44 | 61.0 | 33.8 | 5.4 | 22.5 | 1.62 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.851 | 22.5 | -2.26 | -12.7 | 23.5 | 0.46 | 50.8 | 27.2 | 10.2 | 14.5 | 1.98 | 0.0 |
| learned mitigator (this phase) | 0.791 | 16.5 | -2.02 | -9.3 | 17.2 | 0.45 | 36.3 | 19.1 | 4.9 | 5.8 | 1.75 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S005.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.894 | 151.1 | -2.71 | -18.0 | 27.2 | 0.44 | 61.0 | 33.8 | 5.4 | 22.5 | 1.62 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.851 | 29.8 | -2.26 | -12.9 | 23.7 | 0.46 | 51.2 | 27.5 | 8.3 | 14.5 | 1.97 | – |
| learned mitigator (this phase) | 0.791 | 21.9 | -2.02 | -9.4 | 17.2 | 0.45 | 36.2 | 19.1 | 4.9 | 5.8 | 1.75 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.893 | 122.6 | -2.59 | -17.5 | 27.2 | 0.45 | 61.0 | 33.8 | 5.4 | 22.5 | 1.62 | – |
| Butterworth command reducer only | 0.861 | 1.6 | -2.17 | -10.4 | 23.5 | 0.44 | 52.3 | 28.9 | 8.3 | 15.0 | 1.97 | – |
| learned: command history only | 0.759 | 0.1 | -1.94 | -6.3 | 11.6 | 0.32 | 20.9 | 9.2 | 4.9 | 4.4 | 2.02 | – |
| learned: decoder probs only | 0.792 | 0.1 | -2.01 | -6.0 | 23.2 | 0.50 | 45.1 | 21.9 | 6.3 | 4.8 | 1.14 | – |
| learned: probs + command (deployed) | 0.808 | 0.2 | -2.07 | -6.5 | 26.9 | 0.50 | 50.2 | 23.3 | 4.9 | 5.6 | 1.01 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S005.png)
