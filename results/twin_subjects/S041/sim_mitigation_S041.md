# Sim-in-the-loop jitter mitigation - S041

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.598; probsonly bal. acc 0.602; cmdonly bal. acc 0.413
- output: hard, threshold 0.6, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.899 | 117.0 | -2.81 | -17.4 | 32.6 | 0.50 | 65.2 | 32.5 | 15.1 | 23.0 | 1.25 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.814 | 27.3 | -2.14 | -11.7 | 26.2 | 0.50 | 48.4 | 22.2 | 12.7 | 11.9 | 1.77 | 0.0 |
| learned mitigator (this phase) | 0.773 | 22.3 | -2.00 | -10.4 | 23.6 | 0.50 | 39.3 | 15.8 | 4.9 | 5.6 | 1.53 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S041.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.901 | 155.0 | -2.82 | -18.0 | 32.6 | 0.50 | 65.2 | 32.5 | 15.1 | 23.0 | 1.25 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.814 | 36.2 | -2.15 | -11.9 | 26.2 | 0.50 | 48.3 | 22.2 | 12.7 | 11.9 | 1.77 | – |
| learned mitigator (this phase) | 0.773 | 29.5 | -2.00 | -10.7 | 23.6 | 0.50 | 39.4 | 15.8 | 4.9 | 5.6 | 1.53 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.900 | 125.9 | -2.81 | -17.4 | 32.6 | 0.50 | 65.1 | 32.5 | 15.1 | 23.0 | 1.25 | – |
| Butterworth command reducer only | 0.840 | 1.0 | -2.12 | -9.7 | 29.1 | 0.50 | 55.7 | 26.6 | 10.7 | 14.3 | 1.77 | – |
| learned: command history only | 0.742 | 0.2 | -1.60 | -7.8 | 13.3 | 0.44 | 25.9 | 12.6 | 2.4 | 4.8 | 2.51 | – |
| learned: decoder probs only | 0.788 | 0.3 | -1.79 | -7.4 | 27.6 | 0.49 | 48.5 | 20.9 | 5.4 | 5.3 | 1.41 | – |
| learned: probs + command (deployed) | 0.803 | 0.3 | -1.91 | -7.8 | 29.6 | 0.48 | 54.0 | 24.3 | 6.3 | 4.6 | 1.31 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S041.png)
