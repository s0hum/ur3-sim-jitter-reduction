# Sim-in-the-loop jitter mitigation - S044

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.173; probsonly bal. acc 0.176; cmdonly bal. acc 0.193
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.887 | 103.8 | -3.08 | -17.5 | 23.3 | 0.48 | 50.8 | 27.4 | 10.7 | 16.5 | 0.88 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.847 | 24.9 | -2.28 | -12.2 | 19.8 | 0.48 | 42.1 | 22.3 | 11.2 | 10.9 | 1.21 | 0.0 |
| learned mitigator (this phase) | 0.719 | 6.8 | -1.98 | -13.3 | 1.9 | 0.42 | 3.7 | 1.8 | 2.9 | 3.4 | 2.05 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S044.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.888 | 137.7 | -3.16 | -18.1 | 23.3 | 0.48 | 50.8 | 27.4 | 10.7 | 16.5 | 0.88 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.847 | 33.0 | -2.28 | -12.4 | 19.9 | 0.48 | 42.4 | 22.5 | 11.2 | 10.9 | 1.19 | – |
| learned mitigator (this phase) | 0.719 | 8.5 | -1.97 | -13.4 | 1.9 | 0.42 | 3.7 | 1.8 | 2.9 | 3.4 | 2.05 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.887 | 111.7 | -3.08 | -17.5 | 23.3 | 0.48 | 50.8 | 27.4 | 10.7 | 16.5 | 0.88 | – |
| Butterworth command reducer only | 0.851 | 1.4 | -2.26 | -10.9 | 22.1 | 0.51 | 46.0 | 23.9 | 12.7 | 12.4 | 0.93 | – |
| learned: command history only | 0.709 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.722 | 2.7 | -1.85 | -12.6 | 1.4 | 0.50 | 2.8 | 1.5 | 4.4 | 0.7 | 1.82 | – |
| learned: probs + command (deployed) | 0.717 | 3.3 | -2.05 | -13.0 | 3.1 | 0.50 | 4.9 | 1.7 | 4.9 | 2.9 | 2.83 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S044.png)
