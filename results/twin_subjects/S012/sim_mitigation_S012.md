# Sim-in-the-loop jitter mitigation - S012

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.553; probsonly bal. acc 0.535; cmdonly bal. acc 0.339
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.941 | 105.5 | -2.60 | -17.1 | 19.7 | 0.43 | 49.8 | 30.1 | 3.9 | 16.7 | 1.37 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.913 | 33.7 | -2.28 | -13.4 | 16.7 | 0.42 | 42.2 | 25.6 | 14.1 | 11.6 | 1.84 | 0.0 |
| learned mitigator (this phase) | 0.762 | 22.3 | -2.30 | -12.1 | 3.1 | 0.25 | 18.8 | 15.7 | 2.9 | 2.7 | 2.26 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S012.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.943 | 139.8 | -2.66 | -17.5 | 19.7 | 0.43 | 49.8 | 30.1 | 3.9 | 16.7 | 1.37 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.913 | 44.7 | -2.28 | -13.7 | 16.7 | 0.42 | 42.5 | 25.8 | 14.1 | 11.6 | 1.82 | – |
| learned mitigator (this phase) | 0.762 | 29.5 | -2.30 | -12.3 | 3.1 | 0.25 | 18.8 | 15.7 | 2.9 | 2.7 | 2.25 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.942 | 113.4 | -2.60 | -17.1 | 19.8 | 0.43 | 49.8 | 30.1 | 3.9 | 16.7 | 1.37 | – |
| Butterworth command reducer only | 0.908 | 1.5 | -2.15 | -10.4 | 18.1 | 0.43 | 45.1 | 27.0 | 15.6 | 14.1 | 1.71 | – |
| learned: command history only | 0.741 | 0.1 | -2.28 | -7.6 | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.792 | 0.2 | -2.13 | -8.0 | 11.4 | 0.55 | 27.0 | 15.6 | 3.4 | 3.6 | 1.98 | – |
| learned: probs + command (deployed) | 0.810 | 0.2 | -2.06 | -7.8 | 19.2 | 0.43 | 44.4 | 25.3 | 3.4 | 4.6 | 1.49 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S012.png)
