# Sim-in-the-loop jitter mitigation - S075

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.298; probsonly bal. acc 0.309; cmdonly bal. acc 0.315
- output: hard, threshold 0.4, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.958 | 111.6 | -2.50 | -inf | 15.7 | 0.31 | 50.2 | 34.5 | 11.2 | 22.1 | 1.62 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.910 | 26.7 | -2.49 | -13.0 | 11.5 | 0.27 | 41.7 | 30.2 | 16.6 | 14.5 | 0.92 | 0.0 |
| learned mitigator (this phase) | 0.870 | 19.2 | -2.11 | -10.9 | 16.1 | 0.36 | 49.0 | 32.8 | 12.7 | 13.3 | 2.20 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S075.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.960 | 148.0 | -2.65 | -17.9 | 15.7 | 0.31 | 50.2 | 34.5 | 11.2 | 22.1 | 1.62 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.910 | 35.4 | -2.48 | -13.2 | 11.6 | 0.27 | 41.9 | 30.3 | 15.6 | 14.5 | 0.91 | – |
| learned mitigator (this phase) | 0.870 | 25.4 | -2.11 | -11.1 | 16.1 | 0.36 | 48.9 | 32.8 | 12.7 | 13.3 | 2.20 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.958 | 120.1 | -2.50 | -inf | 15.7 | 0.31 | 50.2 | 34.5 | 11.2 | 22.1 | 1.62 | – |
| Butterworth command reducer only | 0.918 | 1.6 | -2.14 | -10.2 | 13.6 | 0.30 | 45.9 | 32.3 | 11.7 | 15.5 | 1.30 | – |
| learned: command history only | 0.791 | 0.6 | -2.09 | -9.2 | 4.0 | 0.30 | 17.7 | 13.7 | 4.9 | 4.1 | 2.86 | – |
| learned: decoder probs only | 0.876 | 0.6 | -2.16 | -8.6 | 22.0 | 0.44 | 52.7 | 30.7 | 9.3 | 9.9 | 2.07 | – |
| learned: probs + command (deployed) | 0.899 | 0.8 | -2.09 | -9.0 | 20.0 | 0.38 | 59.3 | 39.3 | 13.2 | 14.1 | 2.01 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S075.png)
