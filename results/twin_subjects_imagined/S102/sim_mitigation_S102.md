# Sim-in-the-loop jitter mitigation - S102

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.212; probsonly bal. acc 0.206; cmdonly bal. acc 0.244
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.810 | 100.1 | -2.73 | -17.5 | 11.4 | 0.35 | 36.3 | 24.9 | 4.3 | 19.1 | 1.87 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.795 | 16.5 | -1.79 | -10.9 | 4.9 | 0.14 | 20.3 | 15.4 | 2.0 | 4.1 | 1.84 | 0.0 |
| learned mitigator (this phase) | 0.797 | 13.1 | -1.96 | -13.2 | 3.9 | 0.18 | 27.6 | 23.7 | 3.4 | 5.1 | 1.77 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S102.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.811 | 132.6 | -2.82 | -18.1 | 11.4 | 0.35 | 36.3 | 24.9 | 4.3 | 19.1 | 1.87 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.795 | 21.9 | -1.80 | -11.0 | 4.9 | 0.14 | 20.4 | 15.5 | 2.0 | 4.1 | 1.82 | – |
| learned mitigator (this phase) | 0.797 | 17.0 | -1.96 | -13.3 | 3.9 | 0.18 | 27.6 | 23.7 | 3.4 | 5.1 | 1.77 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.810 | 107.6 | -2.74 | -17.6 | 11.4 | 0.35 | 36.3 | 24.9 | 4.3 | 19.1 | 1.87 | – |
| Butterworth command reducer only | 0.773 | 1.4 | -1.87 | -10.7 | 9.9 | 0.39 | 28.9 | 18.9 | 4.4 | 9.7 | 2.25 | – |
| learned: command history only | 0.859 | 7.7 | -2.14 | -14.0 | 6.1 | 0.27 | 33.1 | 27.1 | 11.6 | 17.9 | 1.69 | – |
| learned: decoder probs only | 0.804 | 5.4 | -1.96 | -12.8 | 4.5 | 0.14 | 30.0 | 25.5 | 3.9 | 7.0 | 2.13 | – |
| learned: probs + command (deployed) | 0.826 | 6.0 | -2.13 | -13.1 | 6.0 | 0.15 | 39.1 | 33.1 | 5.3 | 10.6 | 1.04 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S102.png)
