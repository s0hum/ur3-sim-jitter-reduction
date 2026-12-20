# Sim-in-the-loop jitter mitigation - S051

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.240; probsonly bal. acc 0.230; cmdonly bal. acc 0.240
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.016 | 154.3 | -3.12 | -17.8 | 15.5 | 0.28 | 62.4 | 46.9 | 7.3 | 37.8 | 2.06 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.928 | 25.6 | -2.11 | -12.4 | 8.0 | 0.26 | 41.0 | 33.0 | 8.8 | 12.1 | 2.27 | 0.0 |
| learned mitigator (this phase) | 0.862 | 22.5 | -2.45 | -11.7 | 10.3 | 0.32 | 33.8 | 23.6 | 8.8 | 11.6 | 2.02 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S051.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.019 | 204.5 | -3.13 | -18.2 | 15.5 | 0.28 | 62.4 | 46.9 | 7.3 | 37.8 | 2.06 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.928 | 33.9 | -2.11 | -12.5 | 8.2 | 0.26 | 41.4 | 33.2 | 8.8 | 12.1 | 2.25 | – |
| learned mitigator (this phase) | 0.862 | 29.8 | -2.45 | -12.0 | 10.3 | 0.32 | 33.9 | 23.6 | 8.8 | 11.6 | 2.02 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.017 | 166.0 | -3.12 | -17.8 | 15.5 | 0.28 | 62.4 | 46.9 | 7.3 | 37.8 | 2.06 | – |
| Butterworth command reducer only | 0.937 | 2.2 | -2.28 | -11.3 | 11.8 | 0.28 | 46.2 | 34.3 | 14.6 | 20.4 | 2.34 | – |
| learned: command history only | 0.852 | 0.4 | -1.93 | -8.9 | 5.5 | 0.27 | 27.3 | 21.8 | 10.7 | 9.2 | 2.95 | – |
| learned: decoder probs only | 0.935 | 0.4 | -1.86 | -6.9 | 22.0 | 0.32 | 69.6 | 47.6 | 6.3 | 10.9 | 1.58 | – |
| learned: probs + command (deployed) | 0.910 | 0.4 | -1.92 | -8.4 | 20.3 | 0.38 | 56.1 | 35.7 | 7.3 | 13.1 | 1.93 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S051.png)
