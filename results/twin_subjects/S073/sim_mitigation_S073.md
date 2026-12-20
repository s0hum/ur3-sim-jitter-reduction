# Sim-in-the-loop jitter mitigation - S073

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.437; probsonly bal. acc 0.454; cmdonly bal. acc 0.352
- output: hard, threshold 0.6, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.865 | 111.3 | -2.63 | -17.5 | 23.0 | 0.49 | 43.6 | 20.5 | 5.4 | 19.2 | 1.62 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.809 | 28.0 | -2.34 | -13.2 | 19.2 | 0.57 | 31.4 | 12.2 | 9.3 | 9.2 | 1.43 | 0.0 |
| learned mitigator (this phase) | 0.789 | 20.0 | -2.27 | -10.8 | 23.6 | 0.69 | 33.7 | 10.0 | 4.4 | 5.8 | 1.14 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S073.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.866 | 147.6 | -2.71 | -18.1 | 23.0 | 0.49 | 43.6 | 20.5 | 5.4 | 19.2 | 1.62 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.810 | 37.0 | -2.34 | -13.5 | 19.3 | 0.57 | 31.7 | 12.4 | 9.3 | 9.2 | 1.41 | – |
| learned mitigator (this phase) | 0.789 | 26.6 | -2.27 | -11.0 | 23.6 | 0.69 | 33.7 | 10.0 | 4.4 | 5.8 | 1.13 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.865 | 119.7 | -2.63 | -17.5 | 23.0 | 0.49 | 43.6 | 20.5 | 5.4 | 19.1 | 1.62 | – |
| Butterworth command reducer only | 0.838 | 2.7 | -2.11 | -11.8 | 19.3 | 0.48 | 36.6 | 17.3 | 9.3 | 15.0 | 1.12 | – |
| learned: command history only | 0.741 | 0.2 | -2.10 | -7.9 | 7.7 | 0.64 | 11.6 | 4.0 | 2.0 | 2.7 | 2.23 | – |
| learned: decoder probs only | 0.773 | 0.3 | -1.81 | -7.4 | 31.4 | 0.76 | 42.2 | 10.9 | 6.8 | 3.9 | 1.38 | – |
| learned: probs + command (deployed) | 0.944 | 0.3 | -1.99 | -5.4 | 29.7 | 0.56 | 54.1 | 24.4 | 4.4 | 3.4 | 1.04 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S073.png)
