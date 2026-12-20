# Sim-in-the-loop jitter mitigation - S036

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.209; probsonly bal. acc 0.205; cmdonly bal. acc 0.224
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.990 | 149.2 | -3.49 | -17.8 | 17.5 | 0.27 | 63.6 | 46.1 | 11.2 | 36.4 | 1.88 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.935 | 28.2 | -2.88 | -13.9 | 9.3 | 0.20 | 45.7 | 36.4 | 9.8 | 18.2 | 2.07 | 0.0 |
| learned mitigator (this phase) | 0.868 | 20.5 | -2.10 | -10.6 | 12.5 | 0.30 | 41.6 | 29.2 | 7.8 | 11.2 | 2.08 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S036.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.993 | 197.8 | -3.52 | -18.2 | 17.5 | 0.27 | 63.6 | 46.1 | 11.2 | 36.4 | 1.88 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.935 | 37.3 | -2.90 | -14.1 | 9.5 | 0.20 | 46.1 | 36.6 | 9.8 | 18.2 | 2.05 | – |
| learned mitigator (this phase) | 0.868 | 27.2 | -2.11 | -10.8 | 12.5 | 0.30 | 41.7 | 29.2 | 7.8 | 11.2 | 2.07 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.990 | 160.5 | -3.49 | -17.7 | 17.5 | 0.27 | 63.6 | 46.1 | 11.2 | 36.4 | 1.88 | – |
| Butterworth command reducer only | 0.942 | 3.6 | -2.88 | -12.4 | 13.7 | 0.25 | 54.7 | 41.0 | 20.0 | 29.8 | 1.38 | – |
| learned: command history only | 0.878 | 0.4 | -2.06 | -8.0 | 7.5 | 0.24 | 30.5 | 23.0 | 8.3 | 8.0 | 1.61 | – |
| learned: decoder probs only | 1.010 | 0.4 | -2.03 | -6.8 | 16.2 | 0.23 | 69.9 | 53.7 | 9.3 | 10.2 | 2.53 | – |
| learned: probs + command (deployed) | 0.937 | 0.5 | -2.03 | -7.6 | 19.0 | 0.31 | 64.5 | 45.5 | 9.3 | 12.4 | 1.60 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S036.png)
