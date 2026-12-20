# Sim-in-the-loop jitter mitigation - S017

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.260; probsonly bal. acc 0.277; cmdonly bal. acc 0.230
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.897 | 109.1 | -3.09 | -17.4 | 20.4 | 0.40 | 48.0 | 27.7 | 6.8 | 21.8 | 1.94 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.866 | 23.1 | -2.21 | -11.4 | 16.4 | 0.41 | 37.9 | 21.5 | 6.8 | 12.1 | 2.38 | 0.0 |
| learned mitigator (this phase) | 0.938 | 19.2 | -2.18 | -10.2 | 22.1 | 0.34 | 63.9 | 41.9 | 9.3 | 13.8 | 1.52 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S017.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.899 | 144.7 | -3.13 | -17.9 | 20.4 | 0.40 | 48.0 | 27.7 | 6.8 | 21.8 | 1.94 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.866 | 30.6 | -2.21 | -11.5 | 16.5 | 0.41 | 38.3 | 21.7 | 6.3 | 12.1 | 2.37 | – |
| learned mitigator (this phase) | 0.938 | 25.4 | -2.18 | -10.3 | 22.1 | 0.34 | 63.9 | 41.8 | 9.8 | 13.8 | 1.51 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.898 | 117.4 | -3.11 | -17.4 | 20.4 | 0.40 | 48.0 | 27.7 | 6.8 | 21.8 | 1.94 | – |
| Butterworth command reducer only | 0.867 | 1.5 | -2.12 | -9.9 | 16.7 | 0.42 | 38.4 | 21.7 | 6.8 | 11.9 | 2.37 | – |
| learned: command history only | 0.800 | 0.4 | -1.89 | -7.4 | 12.2 | 0.49 | 23.0 | 10.8 | 8.8 | 7.5 | 2.61 | – |
| learned: decoder probs only | 0.911 | 0.4 | -1.95 | -7.5 | 31.7 | 0.46 | 68.3 | 36.6 | 8.3 | 11.6 | 1.61 | – |
| learned: probs + command (deployed) | 0.942 | 0.5 | -2.05 | -7.6 | 29.7 | 0.42 | 71.5 | 41.8 | 10.7 | 14.8 | 1.35 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S017.png)
