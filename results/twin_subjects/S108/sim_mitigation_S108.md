# Sim-in-the-loop jitter mitigation - S108

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.438; probsonly bal. acc 0.464; cmdonly bal. acc 0.399
- output: hard, threshold 0.6, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.927 | 109.5 | -2.63 | -17.5 | 10.1 | 0.21 | 48.0 | 37.9 | 8.8 | 16.7 | 2.25 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.875 | 24.6 | -2.05 | -13.2 | 9.2 | 0.24 | 38.4 | 29.2 | 7.8 | 9.7 | 2.67 | 0.0 |
| learned mitigator (this phase) | 0.803 | 15.1 | -1.62 | -9.8 | 6.8 | 0.23 | 30.5 | 23.6 | 1.0 | 3.4 | 2.82 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S108.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.928 | 145.2 | -2.69 | -18.0 | 10.1 | 0.21 | 48.0 | 37.9 | 8.8 | 16.7 | 2.25 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.875 | 32.6 | -2.05 | -13.4 | 9.2 | 0.24 | 38.8 | 29.5 | 7.8 | 9.7 | 2.66 | – |
| learned mitigator (this phase) | 0.803 | 20.1 | -1.66 | -9.1 | 6.8 | 0.23 | 30.5 | 23.7 | 1.0 | 3.4 | 2.82 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.927 | 117.8 | -2.63 | -17.4 | 10.1 | 0.21 | 48.0 | 37.9 | 8.8 | 16.7 | 2.25 | – |
| Butterworth command reducer only | 0.886 | 1.6 | -2.04 | -11.2 | 8.7 | 0.22 | 39.7 | 31.0 | 10.7 | 13.6 | 2.66 | – |
| learned: command history only | 0.770 | 0.2 | -1.71 | -8.3 | 2.2 | 0.20 | 10.9 | 8.8 | 1.5 | 1.5 | 2.97 | – |
| learned: decoder probs only | 0.802 | 0.2 | -1.61 | -7.8 | 6.3 | 0.26 | 25.7 | 19.4 | 1.5 | 3.6 | 2.96 | – |
| learned: probs + command (deployed) | 0.804 | 0.3 | -1.70 | -8.1 | 9.7 | 0.30 | 32.3 | 22.6 | 1.5 | 5.1 | 2.82 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S108.png)
