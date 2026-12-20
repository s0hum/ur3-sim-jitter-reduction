# Sim-in-the-loop jitter mitigation - S075

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.337; probsonly bal. acc 0.333; cmdonly bal. acc 0.342
- output: hard, threshold 0.3, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.038 | 151.2 | -2.52 | -15.7 | 6.7 | 0.12 | 64.0 | 57.3 | 11.7 | 34.4 | 2.56 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.965 | 28.3 | -3.00 | -13.2 | 4.9 | 0.12 | 52.0 | 47.0 | 19.0 | 18.7 | 0.64 | 0.0 |
| learned mitigator (this phase) | 0.984 | 22.3 | -2.36 | -10.4 | 6.3 | 0.10 | 58.1 | 51.8 | 17.6 | 13.8 | 1.09 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S075.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.041 | 200.4 | -2.59 | -17.9 | 6.7 | 0.12 | 64.0 | 57.3 | 11.7 | 34.4 | 2.56 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.965 | 37.5 | -3.01 | -13.4 | 4.9 | 0.12 | 52.1 | 47.2 | 18.5 | 18.7 | 0.64 | – |
| learned mitigator (this phase) | 0.984 | 29.5 | -2.36 | -10.6 | 6.3 | 0.10 | 58.1 | 51.8 | 17.6 | 13.8 | 1.08 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.039 | 162.6 | -2.51 | -15.5 | 6.7 | 0.12 | 64.0 | 57.3 | 11.7 | 34.4 | 2.56 | – |
| Butterworth command reducer only | 0.963 | 2.1 | -2.47 | -11.4 | 6.2 | 0.13 | 53.9 | 47.7 | 20.0 | 21.3 | 0.91 | – |
| learned: command history only | 0.955 | 1.2 | -2.68 | -10.6 | 5.4 | 0.12 | 51.3 | 45.9 | 16.1 | 15.3 | 0.41 | – |
| learned: decoder probs only | 1.077 | 1.1 | -2.81 | -8.9 | 2.5 | 0.04 | 72.7 | 70.2 | 15.6 | 14.3 | 0.72 | – |
| learned: probs + command (deployed) | 1.064 | 1.1 | -2.53 | -6.8 | 2.6 | 0.04 | 69.6 | 67.0 | 18.0 | 12.8 | 2.44 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S075.png)
