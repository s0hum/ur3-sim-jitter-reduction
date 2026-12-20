# Sim-in-the-loop jitter mitigation - S082

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.158; probsonly bal. acc 0.172; cmdonly bal. acc 0.191
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.803 | 76.8 | -2.10 | -17.2 | 3.4 | 0.22 | 13.7 | 10.3 | 4.9 | 8.5 | 2.50 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.762 | 19.3 | -1.83 | -11.8 | 0.6 | 0.07 | 6.9 | 6.4 | 3.4 | 2.7 | 0.00 | 0.0 |
| learned mitigator (this phase) | 0.737 | 12.6 | -1.76 | -inf | 0.0 | 0.03 | 1.5 | 1.4 | 2.0 | 1.5 | 0.36 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S082.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.804 | 101.9 | -2.46 | -17.7 | 3.4 | 0.22 | 13.7 | 10.3 | 4.9 | 8.5 | 2.50 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.762 | 25.6 | -1.83 | -12.1 | 0.6 | 0.07 | 7.0 | 6.4 | 3.4 | 2.7 | 0.00 | – |
| learned mitigator (this phase) | 0.737 | 16.6 | -1.92 | -inf | 0.0 | 0.03 | 1.5 | 1.4 | 2.0 | 1.5 | 0.36 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.803 | 82.7 | -2.10 | -17.2 | 3.4 | 0.22 | 13.7 | 10.3 | 4.9 | 8.5 | 2.50 | – |
| Butterworth command reducer only | 0.779 | 1.1 | -1.80 | -10.7 | 2.5 | 0.23 | 10.7 | 8.2 | 4.9 | 5.6 | 1.98 | – |
| learned: command history only | 0.715 | 1.5 | -1.48 | -inf | 0.0 | 0.00 | 0.7 | 0.7 | 0.5 | 0.5 | – | – |
| learned: decoder probs only | 1.199 | 2.0 | -2.43 | 9.2 | 23.1 | 0.25 | 93.6 | 70.5 | 2.9 | 1.0 | 0.00 | – |
| learned: probs + command (deployed) | 1.193 | 2.5 | -2.42 | 6.3 | 23.1 | 0.25 | 92.6 | 69.5 | 3.4 | 1.5 | 0.00 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S082.png)
