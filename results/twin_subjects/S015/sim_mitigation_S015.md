# Sim-in-the-loop jitter mitigation - S015

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.435; probsonly bal. acc 0.436; cmdonly bal. acc 0.370
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.849 | 106.7 | -2.75 | -17.5 | 13.9 | 0.40 | 42.3 | 28.4 | 4.4 | 17.5 | 2.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.812 | 21.7 | -2.30 | -12.1 | 12.1 | 0.44 | 34.5 | 22.4 | 8.8 | 12.4 | 2.41 | 0.0 |
| learned mitigator (this phase) | 0.804 | 19.8 | -2.23 | -10.8 | 15.0 | 0.42 | 38.8 | 23.7 | 5.4 | 7.3 | 1.19 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S015.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.851 | 141.4 | -2.77 | -17.8 | 13.9 | 0.40 | 42.3 | 28.4 | 4.4 | 17.5 | 2.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.812 | 28.7 | -2.30 | -12.2 | 12.1 | 0.44 | 34.8 | 22.7 | 7.8 | 12.4 | 2.40 | – |
| learned mitigator (this phase) | 0.804 | 26.3 | -2.23 | -11.0 | 15.0 | 0.42 | 38.8 | 23.7 | 5.4 | 7.3 | 1.19 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.849 | 114.8 | -2.75 | -17.6 | 13.9 | 0.40 | 42.3 | 28.4 | 4.4 | 17.5 | 2.00 | – |
| Butterworth command reducer only | 0.810 | 1.5 | -2.16 | -10.7 | 12.2 | 0.44 | 34.9 | 22.7 | 7.8 | 12.4 | 2.40 | – |
| learned: command history only | 0.723 | 0.2 | -2.04 | -8.3 | 3.8 | 0.69 | 7.7 | 4.0 | 2.4 | 3.9 | 3.53 | – |
| learned: decoder probs only | 0.859 | 0.3 | -1.93 | -8.6 | 15.4 | 0.33 | 45.5 | 30.1 | 5.9 | 8.7 | 2.41 | – |
| learned: probs + command (deployed) | 0.898 | 0.3 | -2.00 | -8.4 | 18.9 | 0.33 | 54.8 | 35.9 | 5.9 | 9.9 | 1.86 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S015.png)
