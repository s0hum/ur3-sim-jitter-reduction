# Sim-in-the-loop jitter mitigation - S024

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.513; probsonly bal. acc 0.522; cmdonly bal. acc 0.500
- output: hard, threshold 0.5, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.777 | 112.1 | -2.69 | -17.5 | 42.7 | 0.72 | 59.2 | 16.5 | 8.3 | 18.4 | 1.37 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.747 | 29.6 | -2.18 | -14.3 | 38.7 | 0.76 | 50.9 | 12.2 | 9.8 | 11.2 | 1.78 | 0.0 |
| learned mitigator (this phase) | 0.687 | 23.2 | -2.05 | -12.0 | 43.1 | 0.88 | 48.8 | 5.8 | 8.8 | 8.7 | 2.04 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S024.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.779 | 148.7 | -2.78 | -18.0 | 42.7 | 0.72 | 59.2 | 16.5 | 8.3 | 18.4 | 1.37 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.747 | 39.3 | -2.18 | -14.6 | 39.0 | 0.76 | 51.2 | 12.2 | 10.2 | 11.2 | 1.77 | – |
| learned mitigator (this phase) | 0.687 | 30.7 | -2.08 | -12.0 | 43.1 | 0.88 | 48.8 | 5.8 | 8.8 | 8.7 | 2.03 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.777 | 120.6 | -2.69 | -17.4 | 42.7 | 0.72 | 59.2 | 16.5 | 8.3 | 18.4 | 1.37 | – |
| Butterworth command reducer only | 0.751 | 2.7 | -2.26 | -12.3 | 38.9 | 0.74 | 52.7 | 13.8 | 14.1 | 15.0 | 1.61 | – |
| learned: command history only | 0.718 | 0.7 | -1.88 | -9.9 | 33.2 | 0.77 | 42.8 | 9.7 | 6.3 | 9.7 | 2.21 | – |
| learned: decoder probs only | 0.758 | 0.8 | -2.14 | -9.2 | 50.7 | 0.84 | 61.6 | 10.9 | 9.8 | 8.2 | 2.10 | – |
| learned: probs + command (deployed) | 0.662 | 0.8 | -2.13 | -9.4 | 51.8 | 0.91 | 57.2 | 5.4 | 8.8 | 8.2 | 2.00 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S024.png)
