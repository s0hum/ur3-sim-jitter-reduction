# Sim-in-the-loop jitter mitigation - S078

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.241; probsonly bal. acc 0.236; cmdonly bal. acc 0.207
- output: hard, threshold 0.3, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.033 | 136.4 | -2.94 | -17.5 | 18.6 | 0.30 | 65.2 | 46.6 | 13.2 | 31.0 | 1.06 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.983 | 36.6 | -2.68 | -12.3 | 16.6 | 0.31 | 54.2 | 37.6 | 15.1 | 17.2 | 0.82 | 0.0 |
| learned mitigator (this phase) | 0.872 | 21.3 | -2.16 | -11.0 | 9.0 | 0.28 | 32.1 | 23.1 | 9.3 | 10.4 | 1.29 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S078.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.036 | 180.8 | -2.90 | -18.0 | 18.6 | 0.30 | 65.2 | 46.6 | 13.2 | 31.0 | 1.06 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.983 | 48.4 | -2.68 | -12.5 | 16.7 | 0.32 | 54.4 | 37.7 | 15.1 | 17.2 | 0.81 | – |
| learned mitigator (this phase) | 0.872 | 28.3 | -2.16 | -11.2 | 8.9 | 0.28 | 32.0 | 23.1 | 9.3 | 10.4 | 1.28 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.034 | 146.7 | -2.92 | -17.4 | 18.6 | 0.30 | 65.2 | 46.6 | 13.2 | 31.0 | 1.06 | – |
| Butterworth command reducer only | 0.977 | 1.9 | -2.92 | -10.8 | 17.0 | 0.31 | 56.8 | 39.8 | 16.6 | 21.1 | 1.47 | – |
| learned: command history only | 0.954 | 1.2 | -2.35 | -10.1 | 8.5 | 0.16 | 50.9 | 42.4 | 18.5 | 22.8 | 2.55 | – |
| learned: decoder probs only | 1.050 | 1.2 | -2.41 | -9.4 | 23.5 | 0.31 | 76.3 | 52.8 | 16.6 | 18.4 | 0.95 | – |
| learned: probs + command (deployed) | 0.886 | 0.9 | -2.31 | -9.3 | 16.0 | 0.36 | 43.6 | 27.6 | 11.2 | 10.2 | 1.25 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S078.png)
