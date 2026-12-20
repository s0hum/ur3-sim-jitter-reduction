# Sim-in-the-loop jitter mitigation - S016

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.395; probsonly bal. acc 0.403; cmdonly bal. acc 0.339
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.944 | 148.8 | -2.82 | -17.8 | 19.9 | 0.32 | 62.0 | 42.1 | 7.8 | 36.4 | 1.69 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.884 | 25.7 | -2.44 | -13.3 | 16.0 | 0.33 | 47.8 | 31.7 | 10.2 | 19.9 | 2.58 | 0.0 |
| learned mitigator (this phase) | 0.783 | 11.4 | -1.92 | -8.7 | 14.9 | 0.39 | 40.3 | 25.4 | 8.8 | 9.7 | 2.05 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S016.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.947 | 197.3 | -2.83 | -18.1 | 19.9 | 0.32 | 62.0 | 42.1 | 7.8 | 36.4 | 1.69 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.884 | 34.0 | -2.44 | -13.5 | 16.2 | 0.33 | 48.1 | 32.0 | 9.8 | 19.9 | 2.56 | – |
| learned mitigator (this phase) | 0.783 | 15.1 | -1.92 | -8.7 | 14.9 | 0.39 | 40.2 | 25.3 | 8.8 | 9.7 | 2.05 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.944 | 160.1 | -2.82 | -17.7 | 19.9 | 0.32 | 62.0 | 42.1 | 7.8 | 36.4 | 1.69 | – |
| Butterworth command reducer only | 0.870 | 2.1 | -2.28 | -11.3 | 17.4 | 0.35 | 49.9 | 32.4 | 13.7 | 21.6 | 2.17 | – |
| learned: command history only | 0.792 | 0.3 | -2.10 | -8.3 | 9.1 | 0.41 | 26.5 | 17.4 | 8.3 | 6.8 | 2.79 | – |
| learned: decoder probs only | 0.777 | 0.3 | -1.82 | -8.0 | 14.9 | 0.41 | 38.4 | 23.5 | 6.8 | 6.8 | 1.29 | – |
| learned: probs + command (deployed) | 0.792 | 0.4 | -1.92 | -7.9 | 16.0 | 0.37 | 43.8 | 27.8 | 8.8 | 8.2 | 2.03 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S016.png)
