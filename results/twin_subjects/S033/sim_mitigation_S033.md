# Sim-in-the-loop jitter mitigation - S033

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.194; probsonly bal. acc 0.197; cmdonly bal. acc 0.200
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.932 | 122.2 | -2.69 | -17.7 | 13.8 | 0.27 | 49.8 | 36.0 | 6.3 | 21.6 | 2.13 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.905 | 26.0 | -2.26 | -13.5 | 9.4 | 0.25 | 35.8 | 26.5 | 11.7 | 13.6 | 2.27 | 0.0 |
| learned mitigator (this phase) | 0.885 | 13.4 | -2.47 | -14.0 | 15.9 | 0.26 | 51.3 | 35.4 | 5.9 | 14.5 | 1.26 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S033.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.934 | 162.0 | -2.67 | -17.9 | 13.8 | 0.27 | 49.8 | 36.0 | 6.3 | 21.6 | 2.13 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.905 | 34.4 | -2.26 | -13.6 | 9.5 | 0.25 | 36.3 | 26.8 | 11.7 | 13.6 | 2.25 | – |
| learned mitigator (this phase) | 0.885 | 16.8 | -2.48 | -14.1 | 15.9 | 0.26 | 51.4 | 35.5 | 5.9 | 14.5 | 1.26 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.933 | 131.5 | -2.68 | -17.7 | 13.8 | 0.27 | 49.9 | 36.0 | 6.3 | 21.6 | 2.13 | – |
| Butterworth command reducer only | 0.905 | 2.3 | -2.11 | -11.8 | 9.7 | 0.26 | 36.7 | 26.9 | 11.2 | 13.6 | 2.27 | – |
| learned: command history only | 1.164 | 10.4 | -2.71 | -14.4 | 22.4 | 0.24 | 92.8 | 70.4 | 28.3 | 40.0 | 1.29 | – |
| learned: decoder probs only | 0.880 | 6.7 | -2.39 | -13.7 | 16.6 | 0.29 | 55.2 | 38.6 | 6.3 | 15.5 | 1.18 | – |
| learned: probs + command (deployed) | 0.902 | 7.6 | -2.39 | -13.8 | 19.9 | 0.32 | 61.4 | 41.5 | 3.9 | 20.6 | 0.89 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S033.png)
