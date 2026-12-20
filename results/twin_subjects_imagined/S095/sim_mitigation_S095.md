# Sim-in-the-loop jitter mitigation - S095

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.291; probsonly bal. acc 0.298; cmdonly bal. acc 0.310
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.957 | 110.0 | -2.78 | -17.1 | 37.2 | 0.56 | 64.9 | 27.6 | 7.5 | 18.8 | 0.50 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.861 | 27.6 | -2.32 | -10.7 | 30.3 | 0.55 | 51.5 | 21.3 | 7.9 | 9.8 | 1.64 | 0.0 |
| learned mitigator (this phase) | 0.804 | 24.7 | -2.33 | -11.3 | 28.4 | 0.62 | 38.7 | 10.3 | 9.8 | 6.2 | 0.31 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S095.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.958 | 145.8 | -2.79 | -17.7 | 37.2 | 0.56 | 64.9 | 27.6 | 7.5 | 18.8 | 0.50 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.861 | 36.6 | -2.32 | -10.9 | 30.3 | 0.55 | 51.5 | 21.2 | 7.9 | 9.8 | 1.64 | – |
| learned mitigator (this phase) | 0.804 | 32.7 | -2.33 | -11.5 | 28.4 | 0.62 | 38.8 | 10.4 | 9.8 | 6.2 | 0.31 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.957 | 118.3 | -2.78 | -17.1 | 37.2 | 0.56 | 64.9 | 27.6 | 7.5 | 18.8 | 0.50 | – |
| Butterworth command reducer only | 0.883 | 0.4 | -2.28 | -8.1 | 32.4 | 0.55 | 56.0 | 23.6 | 11.2 | 11.0 | 1.43 | – |
| learned: command history only | 0.807 | 0.3 | -2.12 | -7.8 | 20.2 | 0.50 | 37.1 | 16.9 | 7.9 | 4.5 | 1.04 | – |
| learned: decoder probs only | 0.952 | 0.3 | -2.19 | -3.3 | 46.8 | 0.63 | 70.7 | 23.9 | 7.5 | 5.7 | 0.07 | – |
| learned: probs + command (deployed) | 0.930 | 0.3 | -2.42 | -7.0 | 36.0 | 0.55 | 57.6 | 21.7 | 10.3 | 6.7 | 0.14 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S095.png)
