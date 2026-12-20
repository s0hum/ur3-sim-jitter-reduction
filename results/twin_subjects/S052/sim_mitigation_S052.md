# Sim-in-the-loop jitter mitigation - S052

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.456; probsonly bal. acc 0.453; cmdonly bal. acc 0.269
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.991 | 125.3 | -2.52 | -17.2 | 13.0 | 0.18 | 65.2 | 52.2 | 7.8 | 25.0 | 1.63 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.928 | 15.0 | -2.13 | -11.9 | 12.3 | 0.19 | 53.0 | 40.7 | 10.7 | 15.0 | 2.28 | 0.0 |
| learned mitigator (this phase) | 0.721 | 10.9 | -2.06 | -8.8 | 9.0 | 0.53 | 17.0 | 8.0 | 3.9 | 3.6 | 1.94 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S052.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.993 | 166.1 | -2.56 | -17.7 | 13.0 | 0.18 | 65.2 | 52.2 | 7.8 | 25.0 | 1.63 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.928 | 19.8 | -2.13 | -12.0 | 12.4 | 0.19 | 53.3 | 40.9 | 9.3 | 15.0 | 2.26 | – |
| learned mitigator (this phase) | 0.721 | 14.4 | -2.06 | -8.9 | 9.0 | 0.53 | 17.0 | 8.0 | 4.4 | 3.6 | 1.93 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.991 | 134.8 | -2.52 | -17.1 | 13.0 | 0.18 | 65.2 | 52.2 | 7.8 | 25.0 | 1.63 | – |
| Butterworth command reducer only | 0.937 | 1.7 | -2.11 | -11.0 | 12.3 | 0.19 | 55.6 | 43.3 | 11.7 | 17.0 | 2.27 | – |
| learned: command history only | 0.725 | 0.1 | -2.13 | -7.7 | 0.0 | 0.00 | 0.4 | 0.4 | 1.5 | 0.0 | – | – |
| learned: decoder probs only | 0.695 | 0.1 | -1.80 | -6.4 | 7.7 | 0.48 | 11.8 | 4.1 | 1.5 | 2.7 | 1.78 | – |
| learned: probs + command (deployed) | 0.724 | 0.2 | -1.90 | -7.1 | 13.8 | 0.57 | 24.4 | 10.6 | 3.4 | 4.1 | 1.26 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S052.png)
