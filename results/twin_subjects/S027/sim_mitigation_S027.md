# Sim-in-the-loop jitter mitigation - S027

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.172; probsonly bal. acc 0.177; cmdonly bal. acc 0.210
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.918 | 103.1 | -2.53 | -17.3 | 22.5 | 0.46 | 50.0 | 27.5 | 6.8 | 15.8 | 1.94 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.885 | 24.3 | -2.06 | -11.7 | 15.9 | 0.41 | 39.4 | 23.5 | 8.8 | 9.7 | 2.27 | 0.0 |
| learned mitigator (this phase) | 0.713 | 11.1 | -1.89 | -13.5 | 7.7 | 0.42 | 12.7 | 5.0 | 2.4 | 6.1 | 2.14 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S027.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.919 | 136.7 | -2.59 | -17.9 | 22.5 | 0.46 | 50.0 | 27.5 | 6.8 | 15.8 | 1.94 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.885 | 32.2 | -2.06 | -11.8 | 16.1 | 0.41 | 39.7 | 23.6 | 7.8 | 9.7 | 2.26 | – |
| learned mitigator (this phase) | 0.713 | 14.3 | -1.90 | -13.6 | 7.7 | 0.42 | 12.7 | 5.0 | 2.4 | 6.1 | 2.14 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.918 | 110.9 | -2.53 | -17.4 | 22.5 | 0.46 | 50.0 | 27.5 | 6.8 | 15.8 | 1.94 | – |
| Butterworth command reducer only | 0.891 | 1.5 | -2.03 | -10.4 | 18.1 | 0.42 | 43.1 | 25.0 | 8.8 | 11.2 | 2.26 | – |
| learned: command history only | 0.703 | 3.3 | -1.80 | -12.5 | 9.0 | 0.44 | 12.1 | 3.1 | 2.4 | 5.1 | 2.66 | – |
| learned: decoder probs only | 0.748 | 4.7 | -2.05 | -12.5 | 7.2 | 0.36 | 18.0 | 10.8 | 2.4 | 6.1 | 2.25 | – |
| learned: probs + command (deployed) | 0.736 | 5.1 | -2.09 | -13.0 | 10.9 | 0.39 | 21.8 | 10.9 | 3.4 | 8.7 | 2.19 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S027.png)
