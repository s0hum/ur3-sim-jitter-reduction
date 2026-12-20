# Sim-in-the-loop jitter mitigation - S107

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.180; probsonly bal. acc 0.190; cmdonly bal. acc 0.214
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.968 | 134.3 | -3.47 | -17.4 | 16.5 | 0.30 | 54.7 | 38.2 | 13.5 | 27.7 | 1.31 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.926 | 31.9 | -2.32 | -12.9 | 14.3 | 0.29 | 49.3 | 35.0 | 13.1 | 15.3 | 1.78 | 0.0 |
| learned mitigator (this phase) | 0.740 | 15.3 | -2.40 | -13.5 | 4.0 | 0.41 | 10.1 | 6.1 | 4.2 | 3.1 | 1.58 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S107.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.971 | 178.0 | -3.61 | -18.1 | 16.5 | 0.30 | 54.7 | 38.2 | 13.5 | 27.7 | 1.31 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.926 | 42.3 | -2.32 | -13.2 | 14.3 | 0.29 | 49.3 | 35.0 | 13.1 | 15.3 | 1.78 | – |
| learned mitigator (this phase) | 0.740 | 20.0 | -2.40 | -13.7 | 4.0 | 0.41 | 10.1 | 6.1 | 4.2 | 3.1 | 1.58 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.969 | 144.4 | -3.49 | -17.3 | 16.5 | 0.30 | 54.7 | 38.2 | 13.5 | 27.7 | 1.31 | – |
| Butterworth command reducer only | 0.895 | 1.1 | -2.81 | -10.5 | 14.5 | 0.30 | 48.1 | 33.6 | 14.5 | 16.2 | 1.89 | – |
| learned: command history only | 1.114 | 9.5 | -2.65 | -13.4 | 27.1 | 0.30 | 91.2 | 64.1 | 21.5 | 39.1 | 0.56 | – |
| learned: decoder probs only | 0.779 | 5.4 | -1.98 | -13.0 | 8.8 | 0.42 | 22.5 | 13.7 | 9.8 | 7.2 | 1.88 | – |
| learned: probs + command (deployed) | 0.749 | 4.9 | -1.82 | -12.7 | 6.1 | 0.49 | 15.7 | 9.5 | 8.4 | 6.9 | 1.77 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S107.png)
