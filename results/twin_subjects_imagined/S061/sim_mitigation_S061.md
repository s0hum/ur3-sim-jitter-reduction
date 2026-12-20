# Sim-in-the-loop jitter mitigation - S061

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.291; probsonly bal. acc 0.306; cmdonly bal. acc 0.251
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.013 | 152.1 | -2.80 | -17.5 | 30.7 | 0.41 | 76.7 | 46.0 | 12.1 | 37.0 | 0.93 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.938 | 30.2 | -2.72 | -13.4 | 26.0 | 0.44 | 60.4 | 34.4 | 21.0 | 22.2 | 1.18 | 0.0 |
| learned mitigator (this phase) | 0.830 | 19.6 | -2.19 | -10.6 | 11.2 | 0.39 | 28.9 | 17.7 | 9.8 | 7.6 | 0.30 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S061.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.016 | 201.7 | -2.81 | -18.2 | 30.7 | 0.41 | 76.7 | 46.0 | 12.1 | 37.0 | 0.93 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.938 | 40.0 | -2.73 | -13.6 | 26.1 | 0.44 | 60.7 | 34.5 | 21.5 | 22.2 | 1.16 | – |
| learned mitigator (this phase) | 0.831 | 26.0 | -2.19 | -10.7 | 11.2 | 0.39 | 28.9 | 17.7 | 9.8 | 7.6 | 0.29 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.014 | 163.7 | -2.80 | -17.4 | 30.7 | 0.41 | 76.7 | 46.0 | 12.1 | 37.0 | 0.93 | – |
| Butterworth command reducer only | 0.963 | 3.7 | -2.68 | -12.6 | 29.2 | 0.42 | 70.9 | 41.7 | 24.3 | 31.0 | 0.93 | – |
| learned: command history only | 0.764 | 0.3 | -2.25 | -7.5 | 6.4 | 0.52 | 10.6 | 4.2 | 4.2 | 1.9 | 2.19 | – |
| learned: decoder probs only | 0.968 | 0.4 | -2.17 | -6.2 | 22.2 | 0.33 | 64.8 | 42.6 | 8.4 | 6.4 | 0.60 | – |
| learned: probs + command (deployed) | 0.942 | 0.4 | -2.47 | -6.9 | 22.4 | 0.37 | 59.7 | 37.3 | 8.4 | 9.1 | 1.24 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S061.png)
