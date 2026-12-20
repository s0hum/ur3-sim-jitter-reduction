# Sim-in-the-loop jitter mitigation - S071

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.275; probsonly bal. acc 0.343; cmdonly bal. acc 0.270
- output: hard, threshold 0.3, low-pass 1.50 Hz (0.75 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.914 | 109.7 | -2.86 | -17.5 | 15.5 | 0.34 | 45.5 | 30.1 | 13.5 | 18.8 | 1.56 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.869 | 21.2 | -2.15 | -10.7 | 13.5 | 0.34 | 40.4 | 26.9 | 10.3 | 10.0 | 1.81 | 0.0 |
| learned mitigator (this phase) | 0.861 | 23.3 | -2.64 | -13.5 | 7.8 | 0.28 | 30.9 | 23.1 | 9.8 | 8.1 | 0.30 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S071.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.916 | 145.3 | -3.07 | -18.1 | 15.5 | 0.34 | 45.5 | 30.1 | 13.5 | 18.8 | 1.56 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.869 | 28.1 | -2.15 | -10.8 | 13.5 | 0.35 | 40.4 | 26.8 | 10.3 | 10.0 | 1.81 | – |
| learned mitigator (this phase) | 0.861 | 30.7 | -2.65 | -13.7 | 7.8 | 0.28 | 30.9 | 23.0 | 9.8 | 8.1 | 0.30 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.915 | 118.0 | -2.87 | -17.6 | 15.5 | 0.34 | 45.5 | 30.1 | 13.5 | 18.8 | 1.56 | – |
| Butterworth command reducer only | 0.864 | 0.9 | -1.95 | -9.9 | 13.7 | 0.33 | 40.7 | 27.0 | 11.2 | 11.2 | 2.06 | – |
| learned: command history only | 0.918 | 4.1 | -2.50 | -11.9 | 14.7 | 0.31 | 48.9 | 34.2 | 13.5 | 14.1 | 2.03 | – |
| learned: decoder probs only | 1.029 | 5.2 | -2.55 | -5.9 | 13.4 | 0.20 | 66.2 | 52.9 | 14.0 | 12.9 | 0.30 | – |
| learned: probs + command (deployed) | 0.985 | 5.5 | -2.46 | -12.0 | 16.6 | 0.25 | 63.9 | 47.3 | 20.1 | 14.1 | 0.34 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S071.png)
