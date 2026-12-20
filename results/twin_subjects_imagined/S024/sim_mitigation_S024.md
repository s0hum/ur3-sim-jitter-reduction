# Sim-in-the-loop jitter mitigation - S024

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.443; probsonly bal. acc 0.461; cmdonly bal. acc 0.341
- output: hard, threshold 0.5, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.824 | 89.9 | -2.37 | -17.5 | 8.9 | 0.30 | 28.1 | 19.2 | 6.3 | 12.8 | 1.56 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.795 | 20.2 | -1.77 | -11.6 | 5.7 | 0.28 | 19.4 | 13.7 | 4.9 | 5.8 | 2.40 | 0.0 |
| learned mitigator (this phase) | 0.768 | 14.6 | -1.81 | -10.6 | 6.2 | 0.47 | 13.5 | 7.3 | 6.3 | 5.6 | 2.38 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S024.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.825 | 119.2 | -2.52 | -18.1 | 8.9 | 0.30 | 28.1 | 19.2 | 6.3 | 12.8 | 1.56 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.795 | 26.8 | -1.78 | -11.7 | 5.8 | 0.29 | 19.6 | 13.8 | 4.9 | 5.8 | 2.38 | – |
| learned mitigator (this phase) | 0.768 | 19.4 | -1.81 | -10.7 | 6.2 | 0.47 | 13.5 | 7.3 | 6.3 | 5.6 | 2.38 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.824 | 96.7 | -2.37 | -17.6 | 8.9 | 0.30 | 28.1 | 19.2 | 6.3 | 12.8 | 1.56 | – |
| Butterworth command reducer only | 0.791 | 1.3 | -1.85 | -10.6 | 7.5 | 0.31 | 23.4 | 15.9 | 5.9 | 8.0 | 1.75 | – |
| learned: command history only | 0.717 | 0.2 | -1.79 | -9.5 | 0.1 | 0.50 | 0.9 | 0.7 | 1.0 | 0.5 | 3.82 | – |
| learned: decoder probs only | 0.839 | 0.5 | -2.42 | -6.8 | 19.6 | 0.56 | 35.2 | 15.5 | 4.4 | 3.2 | 1.64 | – |
| learned: probs + command (deployed) | 0.781 | 0.6 | -1.77 | -9.1 | 7.1 | 0.42 | 16.4 | 9.3 | 5.4 | 3.6 | 2.36 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S024.png)
