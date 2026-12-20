# Sim-in-the-loop jitter mitigation - S099

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.421; probsonly bal. acc 0.460; cmdonly bal. acc 0.298
- output: hard, threshold 0.5, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.716 | 14.4 | -2.44 | -16.7 | 1.1 | 0.50 | 2.9 | 1.9 | 1.0 | 0.0 | 0.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.710 | 10.2 | -1.61 | -11.4 | 1.9 | 0.50 | 4.0 | 2.1 | 0.5 | 0.0 | 0.00 | 0.0 |
| learned mitigator (this phase) | 0.805 | 22.2 | -2.25 | -13.5 | 3.2 | 0.42 | 22.3 | 19.1 | 5.4 | 4.4 | 0.00 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S099.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.716 | 19.1 | -2.44 | -17.3 | 1.1 | 0.50 | 2.9 | 1.9 | 1.0 | 0.0 | 0.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.710 | 13.5 | -1.62 | -11.6 | 1.9 | 0.50 | 4.0 | 2.1 | 0.5 | 0.0 | 0.00 | – |
| learned mitigator (this phase) | 0.805 | 29.5 | -2.55 | -13.4 | 3.2 | 0.42 | 22.2 | 19.1 | 5.4 | 4.4 | 0.00 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.716 | 15.5 | -2.44 | -16.8 | 1.1 | 0.50 | 2.9 | 1.9 | 1.0 | 0.0 | 0.00 | – |
| Butterworth command reducer only | 0.714 | 0.2 | -1.67 | -inf | 1.3 | 0.50 | 3.4 | 2.1 | 0.5 | 0.0 | 0.00 | – |
| learned: command history only | 0.708 | 0.1 | -1.71 | -9.3 | 1.1 | 0.50 | 2.2 | 1.1 | 0.0 | 0.0 | 0.62 | – |
| learned: decoder probs only | 0.918 | 0.3 | -1.89 | -2.2 | 14.2 | 0.27 | 40.9 | 26.8 | 2.4 | 0.2 | 0.28 | – |
| learned: probs + command (deployed) | 1.188 | 0.2 | -2.36 | 27.0 | 25.2 | 0.25 | 93.4 | 68.3 | 1.0 | 0.5 | 0.00 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S099.png)
