# Sim-in-the-loop jitter mitigation - S045

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.407; probsonly bal. acc 0.418; cmdonly bal. acc 0.390
- output: hard, threshold 0.4, low-pass 0.70 Hz (0.35 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.823 | 89.5 | -2.41 | -17.4 | 14.5 | 0.38 | 32.1 | 17.6 | 6.3 | 9.5 | 1.69 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.789 | 19.4 | -1.93 | -11.7 | 12.8 | 0.45 | 26.2 | 13.4 | 5.4 | 5.3 | 2.34 | 0.0 |
| learned mitigator (this phase) | 0.804 | 26.4 | -2.32 | -13.4 | 13.4 | 0.38 | 31.9 | 18.5 | 6.3 | 7.5 | 1.84 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S045.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.825 | 118.7 | -2.54 | -17.8 | 14.5 | 0.38 | 32.1 | 17.6 | 6.3 | 9.5 | 1.69 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.790 | 25.6 | -1.93 | -11.8 | 13.0 | 0.45 | 26.4 | 13.5 | 5.4 | 5.3 | 2.32 | – |
| learned mitigator (this phase) | 0.804 | 35.0 | -2.33 | -13.6 | 13.4 | 0.38 | 32.1 | 18.7 | 6.3 | 7.5 | 1.82 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.824 | 96.3 | -2.42 | -17.4 | 14.5 | 0.38 | 32.1 | 17.6 | 6.3 | 9.5 | 1.69 | – |
| Butterworth command reducer only | 0.781 | 1.3 | -1.89 | -10.7 | 12.7 | 0.43 | 26.3 | 13.6 | 6.8 | 5.8 | 2.01 | – |
| learned: command history only | 0.768 | 0.9 | -1.89 | -10.4 | 12.1 | 0.47 | 23.6 | 11.6 | 5.4 | 3.9 | 2.30 | – |
| learned: decoder probs only | 0.879 | 1.2 | -1.99 | -10.0 | 17.4 | 0.36 | 51.7 | 34.2 | 7.3 | 5.3 | 1.82 | – |
| learned: probs + command (deployed) | 0.856 | 1.4 | -2.02 | -10.5 | 14.6 | 0.36 | 44.4 | 29.8 | 8.3 | 7.8 | 1.82 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S045.png)
