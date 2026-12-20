# Sim-in-the-loop jitter mitigation - S101

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.151; probsonly bal. acc 0.155; cmdonly bal. acc 0.189
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.008 | 148.6 | -3.03 | -17.9 | 10.5 | 0.22 | 59.2 | 48.7 | 12.1 | 32.9 | 0.88 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.953 | 30.6 | -2.25 | -12.7 | 7.8 | 0.20 | 45.6 | 37.8 | 14.0 | 16.5 | 1.48 | 0.0 |
| learned mitigator (this phase) | 0.729 | 5.1 | -2.69 | -13.3 | 0.0 | 0.00 | 5.2 | 5.2 | 1.9 | 1.2 | – | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S101.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.011 | 196.9 | -3.12 | -18.4 | 10.5 | 0.22 | 59.2 | 48.7 | 12.1 | 32.9 | 0.88 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.954 | 40.6 | -2.25 | -12.8 | 7.8 | 0.20 | 45.9 | 38.0 | 13.5 | 16.5 | 1.47 | – |
| learned mitigator (this phase) | 0.729 | 6.2 | -2.73 | -13.4 | 0.0 | 0.00 | 5.2 | 5.2 | 1.9 | 1.2 | – | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.009 | 159.8 | -3.03 | -17.9 | 10.5 | 0.22 | 59.2 | 48.7 | 12.1 | 32.9 | 0.88 | – |
| Butterworth command reducer only | 0.935 | 2.1 | -2.31 | -11.9 | 8.5 | 0.21 | 46.7 | 38.2 | 15.4 | 19.8 | 0.66 | – |
| learned: command history only | 1.035 | 9.9 | -2.54 | -13.9 | 11.9 | 0.22 | 62.2 | 50.3 | 20.1 | 34.8 | 1.56 | – |
| learned: decoder probs only | 0.704 | 2.3 | -1.56 | -inf | 0.4 | 0.27 | 1.3 | 0.9 | 0.9 | 1.2 | 1.12 | – |
| learned: probs + command (deployed) | 0.739 | 2.7 | -1.71 | -12.7 | 0.2 | 0.02 | 6.9 | 6.8 | 3.7 | 2.4 | 1.70 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S101.png)
