# Sim-in-the-loop jitter mitigation - S063

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.260; probsonly bal. acc 0.265; cmdonly bal. acc 0.214
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.940 | 137.9 | -3.10 | -17.8 | 8.3 | 0.23 | 42.3 | 33.9 | 10.7 | 29.6 | 2.25 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.889 | 26.9 | -2.31 | -13.0 | 6.4 | 0.24 | 31.1 | 24.7 | 7.8 | 10.4 | 2.09 | 0.0 |
| learned mitigator (this phase) | 0.816 | 25.4 | -2.21 | -11.9 | 9.4 | 0.35 | 22.4 | 12.9 | 7.3 | 7.3 | 2.88 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S063.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.943 | 182.9 | -3.11 | -18.2 | 8.3 | 0.23 | 42.3 | 33.9 | 10.7 | 29.6 | 2.25 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.889 | 35.6 | -2.30 | -13.2 | 6.4 | 0.24 | 31.3 | 24.9 | 7.3 | 10.4 | 2.07 | – |
| learned mitigator (this phase) | 0.816 | 33.7 | -2.21 | -12.2 | 9.5 | 0.35 | 22.4 | 13.0 | 7.3 | 7.3 | 2.88 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.941 | 148.4 | -3.11 | -17.8 | 8.3 | 0.23 | 42.3 | 34.0 | 10.7 | 29.6 | 2.25 | – |
| Butterworth command reducer only | 0.880 | 1.9 | -2.45 | -11.1 | 6.0 | 0.22 | 32.8 | 26.8 | 15.6 | 15.8 | 2.30 | – |
| learned: command history only | 0.728 | 0.2 | -1.77 | -8.9 | 0.0 | 0.00 | 4.5 | 4.5 | 2.4 | 0.0 | – | – |
| learned: decoder probs only | 0.859 | 0.3 | -2.07 | -7.8 | 14.5 | 0.28 | 41.9 | 27.4 | 4.9 | 4.4 | 2.23 | – |
| learned: probs + command (deployed) | 0.936 | 0.4 | -2.20 | -8.6 | 13.7 | 0.26 | 46.1 | 32.4 | 11.7 | 8.7 | 1.81 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S063.png)
