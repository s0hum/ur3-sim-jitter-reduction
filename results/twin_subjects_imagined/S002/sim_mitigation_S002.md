# Sim-in-the-loop jitter mitigation - S002

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.221; probsonly bal. acc 0.202; cmdonly bal. acc 0.208
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.952 | 107.4 | -2.64 | -17.3 | 20.6 | 0.41 | 55.3 | 34.7 | 11.2 | 16.2 | 1.88 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.930 | 22.9 | -2.14 | -11.4 | 18.2 | 0.41 | 50.5 | 32.4 | 7.3 | 8.2 | 0.97 | 0.0 |
| learned mitigator (this phase) | 0.907 | 24.3 | -2.34 | -11.4 | 18.5 | 0.36 | 52.7 | 34.3 | 13.2 | 13.3 | 0.35 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S002.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.954 | 142.4 | -2.79 | -18.0 | 20.6 | 0.41 | 55.3 | 34.7 | 11.2 | 16.2 | 1.88 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.930 | 30.4 | -2.15 | -11.5 | 18.3 | 0.42 | 50.7 | 32.5 | 7.3 | 8.5 | 0.95 | – |
| learned mitigator (this phase) | 0.907 | 32.2 | -2.34 | -11.6 | 18.4 | 0.36 | 52.7 | 34.3 | 13.2 | 13.3 | 0.35 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.952 | 115.6 | -2.64 | -17.3 | 20.6 | 0.41 | 55.3 | 34.7 | 11.2 | 16.2 | 1.88 | – |
| Butterworth command reducer only | 0.914 | 1.5 | -2.31 | -10.6 | 19.2 | 0.41 | 51.9 | 32.7 | 13.2 | 12.8 | 2.07 | – |
| learned: command history only | 0.711 | 0.1 | -1.73 | -8.4 | 1.8 | 0.50 | 4.1 | 2.3 | 2.4 | 1.0 | 0.08 | – |
| learned: decoder probs only | 0.713 | 0.1 | -1.67 | -8.6 | 3.2 | 0.42 | 7.5 | 4.3 | 1.0 | 1.2 | 1.32 | – |
| learned: probs + command (deployed) | 1.055 | 0.4 | -2.35 | -7.3 | 23.3 | 0.30 | 75.1 | 51.8 | 12.7 | 14.1 | 0.96 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S002.png)
