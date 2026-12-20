# Sim-in-the-loop jitter mitigation - S020

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.271; probsonly bal. acc 0.257; cmdonly bal. acc 0.197
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.901 | 117.4 | -2.93 | -17.7 | 14.3 | 0.39 | 41.6 | 27.3 | 7.8 | 20.4 | 1.06 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.784 | 21.5 | -2.10 | -9.6 | 13.3 | 0.57 | 25.2 | 11.9 | 5.4 | 3.6 | 1.41 | 0.0 |
| learned mitigator (this phase) | 0.789 | 16.6 | -2.02 | -10.5 | 9.4 | 0.28 | 20.5 | 11.1 | 4.9 | 4.8 | 0.44 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S020.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.903 | 155.7 | -3.02 | -18.2 | 14.3 | 0.39 | 41.6 | 27.3 | 7.8 | 20.4 | 1.06 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.784 | 28.5 | -2.11 | -9.8 | 13.3 | 0.57 | 25.2 | 11.8 | 5.4 | 3.6 | 1.40 | – |
| learned mitigator (this phase) | 0.789 | 22.0 | -2.02 | -10.7 | 9.4 | 0.28 | 20.5 | 11.2 | 4.9 | 4.8 | 0.43 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.901 | 126.3 | -2.93 | -17.7 | 14.3 | 0.39 | 41.6 | 27.3 | 7.8 | 20.4 | 1.06 | – |
| Butterworth command reducer only | 0.788 | 0.4 | -2.52 | -9.1 | 15.5 | 0.51 | 32.8 | 17.3 | 9.3 | 9.7 | 1.03 | – |
| learned: command history only | 0.709 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.941 | 0.2 | -2.17 | -4.0 | 16.1 | 0.23 | 45.3 | 29.2 | 4.9 | 1.9 | 0.00 | – |
| learned: probs + command (deployed) | 0.952 | 0.3 | -2.27 | -7.4 | 14.2 | 0.23 | 45.8 | 31.6 | 5.9 | 5.6 | 0.00 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S020.png)
