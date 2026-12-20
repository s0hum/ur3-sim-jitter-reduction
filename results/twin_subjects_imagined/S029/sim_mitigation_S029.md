# Sim-in-the-loop jitter mitigation - S029

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.569; probsonly bal. acc 0.584; cmdonly bal. acc 0.496
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.767 | 89.4 | -2.50 | -16.9 | 47.3 | 0.79 | 59.8 | 12.5 | 5.2 | 16.4 | 1.88 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.754 | 18.3 | -2.12 | -11.6 | 38.4 | 0.81 | 48.2 | 9.8 | 5.2 | 8.9 | 2.34 | 0.0 |
| learned mitigator (this phase) | 0.735 | 16.4 | -2.25 | -9.5 | 48.4 | 0.85 | 56.6 | 8.2 | 6.6 | 8.9 | 1.32 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S029.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.768 | 118.5 | -2.50 | -17.7 | 47.3 | 0.79 | 59.8 | 12.5 | 5.2 | 16.4 | 1.88 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.753 | 24.2 | -2.12 | -11.8 | 38.7 | 0.81 | 48.6 | 9.8 | 5.2 | 8.9 | 2.32 | – |
| learned mitigator (this phase) | 0.735 | 21.7 | -2.25 | -9.6 | 48.4 | 0.85 | 56.5 | 8.1 | 6.6 | 8.9 | 1.32 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.768 | 96.2 | -2.50 | -17.0 | 47.3 | 0.79 | 59.8 | 12.5 | 5.2 | 16.4 | 1.88 | – |
| Butterworth command reducer only | 0.770 | 1.3 | -2.11 | -9.1 | 42.6 | 0.77 | 55.6 | 13.0 | 4.7 | 13.5 | 2.20 | – |
| learned: command history only | 0.825 | 0.3 | -1.94 | -7.3 | 32.4 | 0.69 | 47.7 | 15.3 | 4.3 | 9.6 | 2.70 | – |
| learned: decoder probs only | 0.777 | 0.3 | -2.07 | -7.0 | 58.4 | 0.85 | 68.5 | 10.1 | 5.7 | 8.4 | 1.18 | – |
| learned: probs + command (deployed) | 0.784 | 0.3 | -2.17 | -6.8 | 50.3 | 0.83 | 60.2 | 9.9 | 7.1 | 9.4 | 1.32 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S029.png)
