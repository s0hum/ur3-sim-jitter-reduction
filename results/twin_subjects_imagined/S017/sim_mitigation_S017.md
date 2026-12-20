# Sim-in-the-loop jitter mitigation - S017

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.243; probsonly bal. acc 0.227; cmdonly bal. acc 0.245
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.930 | 128.3 | -2.77 | -17.8 | 10.8 | 0.19 | 46.3 | 35.5 | 7.8 | 25.0 | 1.93 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.888 | 19.7 | -2.06 | -12.0 | 8.1 | 0.20 | 33.3 | 25.1 | 9.8 | 12.8 | 2.71 | 0.0 |
| learned mitigator (this phase) | 0.846 | 17.7 | -2.17 | -13.6 | 7.8 | 0.18 | 33.9 | 26.1 | 2.9 | 7.0 | 2.50 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S017.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.932 | 170.1 | -2.77 | -18.0 | 10.8 | 0.19 | 46.3 | 35.5 | 7.8 | 25.0 | 1.93 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.888 | 26.1 | -2.07 | -12.1 | 8.3 | 0.20 | 33.6 | 25.4 | 9.3 | 12.8 | 2.69 | – |
| learned mitigator (this phase) | 0.846 | 23.0 | -2.18 | -13.7 | 7.8 | 0.18 | 33.9 | 26.2 | 2.9 | 7.0 | 2.50 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.931 | 138.0 | -2.77 | -17.8 | 10.8 | 0.19 | 46.3 | 35.4 | 7.8 | 25.0 | 1.93 | – |
| Butterworth command reducer only | 0.876 | 1.8 | -2.16 | -11.7 | 7.4 | 0.17 | 35.7 | 28.3 | 9.3 | 14.3 | 2.33 | – |
| learned: command history only | 1.115 | 8.0 | -2.74 | -10.2 | 23.7 | 0.28 | 85.3 | 61.7 | 20.0 | 23.8 | 1.19 | – |
| learned: decoder probs only | 0.850 | 4.5 | -2.22 | -12.3 | 11.5 | 0.25 | 41.2 | 29.7 | 3.4 | 6.5 | 1.55 | – |
| learned: probs + command (deployed) | 0.881 | 5.8 | -2.42 | -12.6 | 12.8 | 0.28 | 44.1 | 31.3 | 3.9 | 9.7 | 2.12 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S017.png)
