# Sim-in-the-loop jitter mitigation - S085

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.542; probsonly bal. acc 0.543; cmdonly bal. acc 0.500
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.911 | 106.0 | -2.48 | -17.3 | 21.4 | 0.41 | 52.0 | 30.6 | 6.3 | 14.1 | 1.24 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.867 | 30.7 | -2.46 | -13.2 | 19.4 | 0.44 | 43.8 | 24.3 | 10.7 | 9.9 | 1.91 | 0.0 |
| learned mitigator (this phase) | 0.875 | 29.6 | -2.21 | -11.2 | 20.7 | 0.40 | 48.0 | 27.2 | 9.3 | 9.9 | 2.00 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S085.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.912 | 140.6 | -2.54 | -17.7 | 21.4 | 0.41 | 52.0 | 30.6 | 6.3 | 14.1 | 1.24 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.867 | 40.7 | -2.48 | -13.4 | 19.5 | 0.44 | 43.8 | 24.3 | 10.7 | 9.9 | 1.90 | – |
| learned mitigator (this phase) | 0.875 | 39.2 | -2.21 | -11.4 | 20.8 | 0.40 | 48.0 | 27.2 | 9.3 | 9.9 | 2.00 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.911 | 114.0 | -2.48 | -17.3 | 21.4 | 0.41 | 51.9 | 30.6 | 6.3 | 14.1 | 1.24 | – |
| Butterworth command reducer only | 0.871 | 1.5 | -2.13 | -10.3 | 20.5 | 0.42 | 46.5 | 26.0 | 13.2 | 12.1 | 1.56 | – |
| learned: command history only | 0.844 | 0.4 | -2.23 | -8.4 | 18.1 | 0.43 | 41.8 | 23.6 | 8.3 | 7.8 | 2.17 | – |
| learned: decoder probs only | 0.925 | 0.4 | -2.27 | -8.5 | 27.1 | 0.41 | 64.4 | 37.2 | 9.8 | 9.9 | 2.00 | – |
| learned: probs + command (deployed) | 0.896 | 0.4 | -2.26 | -8.6 | 25.9 | 0.41 | 60.0 | 34.1 | 9.3 | 9.9 | 2.00 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S085.png)
