# Sim-in-the-loop jitter mitigation - S009

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.380; probsonly bal. acc 0.408; cmdonly bal. acc 0.293
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.793 | 76.7 | -2.07 | -inf | 9.3 | 0.56 | 17.0 | 7.7 | 5.9 | 8.2 | 1.25 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.785 | 15.3 | -1.90 | -12.1 | 7.5 | 0.61 | 13.1 | 5.6 | 4.9 | 4.1 | 1.46 | 0.0 |
| learned mitigator (this phase) | 0.751 | 16.3 | -1.80 | -12.5 | 2.6 | 0.31 | 8.4 | 5.7 | 1.5 | 1.7 | 2.35 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S009.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.794 | 101.8 | -2.48 | -17.7 | 9.3 | 0.56 | 17.0 | 7.7 | 5.9 | 8.2 | 1.25 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.785 | 20.2 | -1.92 | -12.2 | 7.5 | 0.61 | 13.2 | 5.7 | 4.9 | 4.1 | 1.44 | – |
| learned mitigator (this phase) | 0.751 | 21.6 | -2.03 | -11.9 | 2.6 | 0.31 | 8.4 | 5.7 | 1.5 | 1.7 | 2.35 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.794 | 82.5 | -2.07 | -inf | 9.3 | 0.56 | 16.9 | 7.7 | 5.9 | 8.2 | 1.25 | – |
| Butterworth command reducer only | 0.776 | 1.2 | -1.75 | -10.9 | 7.9 | 0.64 | 12.9 | 5.0 | 4.4 | 3.2 | 1.52 | – |
| learned: command history only | 0.706 | 0.1 | -1.65 | -8.0 | 4.9 | 0.87 | 5.6 | 0.7 | 1.5 | 0.0 | 1.40 | – |
| learned: decoder probs only | 1.090 | 0.2 | -2.04 | 7.9 | 20.0 | 0.21 | 69.7 | 49.6 | 2.0 | 1.0 | 0.00 | – |
| learned: probs + command (deployed) | 1.085 | 0.2 | -2.06 | 11.2 | 20.4 | 0.21 | 68.9 | 48.5 | 2.0 | 1.2 | 1.51 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S009.png)
