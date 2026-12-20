# Sim-in-the-loop jitter mitigation - S020

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.231; probsonly bal. acc 0.204; cmdonly bal. acc 0.231
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.039 | 141.6 | -2.60 | -17.6 | 21.1 | 0.27 | 71.1 | 50.1 | 11.2 | 25.9 | 0.50 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.931 | 30.3 | -2.15 | -10.9 | 19.6 | 0.30 | 48.5 | 28.9 | 7.8 | 7.5 | 0.43 | 0.0 |
| learned mitigator (this phase) | 0.914 | 20.9 | -2.54 | -13.8 | 7.7 | 0.22 | 37.6 | 29.9 | 16.6 | 10.4 | 0.52 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S020.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.041 | 187.6 | -2.62 | -17.8 | 21.1 | 0.27 | 71.1 | 50.1 | 11.2 | 25.9 | 0.50 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.931 | 40.1 | -2.15 | -11.2 | 19.6 | 0.30 | 48.6 | 29.0 | 7.8 | 7.5 | 0.43 | – |
| learned mitigator (this phase) | 0.915 | 27.0 | -2.55 | -14.0 | 7.7 | 0.22 | 37.6 | 29.9 | 16.6 | 10.4 | 0.52 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.039 | 152.3 | -2.61 | -17.5 | 21.1 | 0.27 | 71.2 | 50.1 | 11.2 | 25.9 | 0.50 | – |
| Butterworth command reducer only | 0.911 | 0.4 | -2.07 | -9.6 | 21.0 | 0.31 | 53.8 | 32.8 | 10.7 | 10.2 | 0.38 | – |
| learned: command history only | 1.128 | 9.7 | -2.68 | -13.1 | 20.4 | 0.23 | 88.2 | 67.8 | 22.0 | 32.7 | 0.43 | – |
| learned: decoder probs only | 1.164 | 6.7 | -2.52 | -6.9 | 19.0 | 0.21 | 91.3 | 72.3 | 10.2 | 13.3 | 1.28 | – |
| learned: probs + command (deployed) | 0.949 | 7.2 | -2.30 | -13.4 | 10.7 | 0.23 | 47.3 | 36.6 | 17.6 | 11.4 | 0.34 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S020.png)
