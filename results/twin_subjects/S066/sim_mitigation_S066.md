# Sim-in-the-loop jitter mitigation - S066

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.231; probsonly bal. acc 0.237; cmdonly bal. acc 0.280
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.968 | 131.8 | -2.97 | -17.2 | 38.7 | 0.48 | 80.8 | 42.1 | 9.3 | 32.0 | 1.31 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.901 | 29.5 | -2.36 | -11.9 | 33.7 | 0.50 | 68.0 | 34.2 | 12.1 | 20.0 | 1.72 | 0.0 |
| learned mitigator (this phase) | 0.950 | 29.4 | -2.70 | -14.5 | 26.4 | 0.36 | 71.5 | 45.1 | 19.6 | 29.6 | 1.46 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S066.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.971 | 174.7 | -2.98 | -18.1 | 38.7 | 0.48 | 80.8 | 42.1 | 9.3 | 32.0 | 1.31 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.901 | 39.1 | -2.36 | -12.0 | 33.9 | 0.50 | 68.3 | 34.4 | 9.8 | 20.0 | 1.70 | – |
| learned mitigator (this phase) | 0.950 | 38.3 | -2.70 | -14.8 | 26.4 | 0.36 | 71.5 | 45.1 | 19.6 | 29.6 | 1.46 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.969 | 141.8 | -2.99 | -17.0 | 38.7 | 0.48 | 80.8 | 42.1 | 9.3 | 32.0 | 1.31 | – |
| Butterworth command reducer only | 0.904 | 1.9 | -2.48 | -11.0 | 37.1 | 0.50 | 74.5 | 37.4 | 11.2 | 26.2 | 1.57 | – |
| learned: command history only | 1.036 | 9.5 | -2.67 | -13.4 | 35.0 | 0.38 | 91.6 | 56.6 | 17.3 | 39.8 | 0.45 | – |
| learned: decoder probs only | 0.999 | 7.7 | -2.50 | -9.9 | 35.3 | 0.38 | 93.8 | 58.5 | 17.7 | 23.6 | 1.15 | – |
| learned: probs + command (deployed) | 1.041 | 9.1 | -2.59 | -13.3 | 31.5 | 0.34 | 93.3 | 61.7 | 14.9 | 36.5 | 1.35 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S066.png)
