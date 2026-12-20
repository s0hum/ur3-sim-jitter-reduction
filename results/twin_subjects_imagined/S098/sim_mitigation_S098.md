# Sim-in-the-loop jitter mitigation - S098

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.417; probsonly bal. acc 0.402; cmdonly bal. acc 0.385
- output: hard, threshold 0.5, low-pass 1.00 Hz (0.5 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.979 | 134.8 | -2.91 | -17.5 | 15.7 | 0.26 | 58.3 | 42.6 | 13.2 | 26.7 | 0.44 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.908 | 28.3 | -2.63 | -13.1 | 14.7 | 0.28 | 50.2 | 35.6 | 17.1 | 16.0 | 0.17 | 0.0 |
| learned mitigator (this phase) | 0.868 | 28.3 | -2.96 | -13.4 | 9.1 | 0.28 | 33.1 | 24.0 | 19.0 | 13.8 | 1.56 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S098.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.981 | 178.7 | -3.14 | -18.4 | 15.7 | 0.26 | 58.3 | 42.6 | 13.2 | 26.7 | 0.44 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.908 | 37.5 | -2.64 | -13.3 | 14.7 | 0.28 | 50.4 | 35.7 | 16.6 | 16.0 | 0.16 | – |
| learned mitigator (this phase) | 0.868 | 37.5 | -2.97 | -13.6 | 9.2 | 0.28 | 33.3 | 24.2 | 18.0 | 13.8 | 1.54 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.979 | 145.0 | -2.91 | -17.5 | 15.7 | 0.26 | 58.3 | 42.6 | 13.2 | 26.7 | 0.44 | – |
| Butterworth command reducer only | 0.911 | 1.9 | -2.32 | -11.1 | 15.9 | 0.29 | 52.7 | 36.8 | 18.0 | 17.9 | 0.62 | – |
| learned: command history only | 0.821 | 1.8 | -2.10 | -11.0 | 12.6 | 0.37 | 33.5 | 20.8 | 9.3 | 8.7 | 0.52 | – |
| learned: decoder probs only | 0.803 | 1.5 | -2.06 | -11.1 | 5.9 | 0.29 | 21.0 | 15.1 | 8.8 | 5.1 | 0.62 | – |
| learned: probs + command (deployed) | 0.917 | 2.5 | -2.68 | -11.5 | 9.4 | 0.21 | 43.7 | 34.3 | 21.5 | 12.6 | 1.14 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S098.png)
