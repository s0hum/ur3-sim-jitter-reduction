# Sim-in-the-loop jitter mitigation - S051

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.259; probsonly bal. acc 0.257; cmdonly bal. acc 0.242
- output: hard, threshold 0.3, low-pass 1.00 Hz (0.5 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.025 | 152.5 | -2.65 | -17.7 | 9.2 | 0.15 | 61.4 | 52.3 | 12.3 | 33.2 | 1.44 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.918 | 23.0 | -2.13 | -12.0 | 5.3 | 0.18 | 40.3 | 35.0 | 8.1 | 5.8 | 0.71 | 0.0 |
| learned mitigator (this phase) | 0.955 | 27.7 | -2.35 | -13.4 | 6.2 | 0.12 | 50.7 | 44.5 | 18.0 | 16.8 | 2.05 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S051.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.029 | 202.1 | -2.65 | -18.0 | 9.2 | 0.15 | 61.4 | 52.3 | 12.3 | 33.2 | 1.44 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.918 | 30.5 | -2.13 | -12.2 | 5.4 | 0.18 | 40.4 | 35.0 | 8.1 | 5.8 | 0.70 | – |
| learned mitigator (this phase) | 0.955 | 36.6 | -2.38 | -13.4 | 6.2 | 0.12 | 50.8 | 44.6 | 18.0 | 16.8 | 2.04 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.026 | 164.1 | -2.65 | -17.6 | 9.2 | 0.15 | 61.4 | 52.3 | 12.3 | 33.2 | 1.44 | – |
| Butterworth command reducer only | 0.968 | 3.7 | -2.58 | -12.7 | 8.0 | 0.15 | 52.9 | 44.9 | 24.2 | 22.4 | 1.66 | – |
| learned: command history only | 0.935 | 2.9 | -2.45 | -11.9 | 6.8 | 0.16 | 42.7 | 35.9 | 16.6 | 13.7 | 1.36 | – |
| learned: decoder probs only | 1.133 | 2.0 | -2.97 | 2.5 | 9.2 | 0.12 | 84.6 | 75.5 | 9.0 | 7.9 | 0.26 | – |
| learned: probs + command (deployed) | 1.133 | 3.0 | -2.51 | -8.5 | 10.8 | 0.13 | 85.9 | 75.1 | 18.0 | 17.6 | 1.14 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S051.png)
