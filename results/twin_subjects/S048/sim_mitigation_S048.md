# Sim-in-the-loop jitter mitigation - S048

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.507; probsonly bal. acc 0.511; cmdonly bal. acc 0.411
- output: soft, low-pass 0.70 Hz (0.35 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.978 | 119.3 | -2.54 | -17.5 | 9.2 | 0.15 | 63.6 | 54.4 | 5.9 | 19.2 | 1.57 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.938 | 18.4 | -2.23 | -12.5 | 8.2 | 0.15 | 53.8 | 45.6 | 9.3 | 12.6 | 1.47 | 0.0 |
| learned mitigator (this phase) | 0.772 | 11.0 | -2.29 | -10.3 | 3.9 | 0.14 | 27.6 | 23.7 | 5.9 | 4.8 | 2.06 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S048.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.980 | 158.1 | -2.53 | -17.9 | 9.2 | 0.15 | 63.6 | 54.4 | 5.9 | 19.2 | 1.57 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.938 | 24.3 | -2.23 | -12.6 | 8.3 | 0.15 | 54.0 | 45.8 | 8.8 | 12.6 | 1.45 | – |
| learned mitigator (this phase) | 0.772 | 14.6 | -2.29 | -10.4 | 3.9 | 0.14 | 27.7 | 23.7 | 5.9 | 4.8 | 2.06 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.978 | 128.3 | -2.54 | -17.5 | 9.2 | 0.15 | 63.6 | 54.4 | 5.9 | 19.1 | 1.57 | – |
| Butterworth command reducer only | 0.938 | 1.7 | -2.22 | -11.3 | 8.1 | 0.14 | 55.8 | 47.7 | 9.3 | 13.8 | 1.46 | – |
| learned: command history only | 0.773 | 0.4 | -2.05 | -8.5 | 2.0 | 0.09 | 20.5 | 18.5 | 10.2 | 5.6 | 2.29 | – |
| learned: decoder probs only | 0.823 | 0.4 | -2.35 | -8.5 | 3.9 | 0.10 | 32.2 | 28.3 | 7.3 | 5.1 | 1.84 | – |
| learned: probs + command (deployed) | 0.827 | 0.4 | -2.38 | -8.8 | 3.9 | 0.09 | 34.6 | 30.7 | 7.8 | 4.8 | 2.06 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S048.png)
