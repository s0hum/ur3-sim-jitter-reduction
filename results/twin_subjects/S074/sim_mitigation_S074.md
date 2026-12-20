# Sim-in-the-loop jitter mitigation - S074

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.218; probsonly bal. acc 0.211; cmdonly bal. acc 0.251
- output: hard, threshold 0.3, low-pass 1.50 Hz (0.75 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.999 | 139.3 | -2.57 | -17.3 | 36.4 | 0.47 | 76.1 | 39.7 | 10.7 | 33.2 | 1.12 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.916 | 27.5 | -2.27 | -12.0 | 29.9 | 0.49 | 59.9 | 30.0 | 12.2 | 13.8 | 1.62 | 0.0 |
| learned mitigator (this phase) | 0.961 | 16.0 | -2.58 | -13.4 | 26.9 | 0.35 | 70.3 | 43.4 | 20.0 | 25.5 | 1.91 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S074.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.001 | 184.7 | -2.57 | -17.7 | 36.4 | 0.47 | 76.1 | 39.7 | 10.7 | 33.2 | 1.12 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.916 | 36.5 | -2.27 | -12.3 | 29.8 | 0.49 | 59.9 | 30.1 | 12.2 | 13.8 | 1.62 | – |
| learned mitigator (this phase) | 0.961 | 20.2 | -2.59 | -13.6 | 27.0 | 0.35 | 70.3 | 43.3 | 20.0 | 25.5 | 1.91 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.999 | 149.8 | -2.57 | -17.3 | 36.4 | 0.47 | 76.1 | 39.6 | 10.7 | 33.2 | 1.12 | – |
| Butterworth command reducer only | 0.922 | 1.2 | -2.19 | -10.0 | 30.5 | 0.45 | 65.1 | 34.7 | 15.1 | 21.3 | 1.47 | – |
| learned: command history only | 0.988 | 5.0 | -2.47 | -12.4 | 17.0 | 0.26 | 64.4 | 47.5 | 21.0 | 23.0 | 1.89 | – |
| learned: decoder probs only | 0.853 | 4.2 | -2.27 | -12.1 | 15.7 | 0.37 | 41.1 | 25.4 | 9.8 | 13.1 | 1.98 | – |
| learned: probs + command (deployed) | 1.056 | 6.4 | -2.57 | -13.4 | 23.5 | 0.29 | 83.6 | 60.1 | 20.5 | 31.3 | 1.91 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S074.png)
