# Sim-in-the-loop jitter mitigation - S054

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.514; probsonly bal. acc 0.547; cmdonly bal. acc 0.441
- output: soft, low-pass 1.00 Hz (0.5 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.715 | 94.5 | -2.66 | -17.5 | 32.1 | 0.70 | 46.0 | 13.8 | 3.4 | 15.5 | 2.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.703 | 16.0 | -1.88 | -11.3 | 26.2 | 0.72 | 36.4 | 10.2 | 3.9 | 10.2 | 2.58 | 0.0 |
| learned mitigator (this phase) | 0.662 | 5.3 | -1.93 | -9.6 | 25.0 | 0.71 | 34.8 | 9.7 | 2.0 | 6.5 | 2.19 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S054.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.717 | 125.3 | -2.68 | -18.0 | 32.1 | 0.70 | 46.0 | 13.8 | 3.4 | 15.5 | 2.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.702 | 21.1 | -1.89 | -11.4 | 26.4 | 0.72 | 36.8 | 10.3 | 3.4 | 10.2 | 2.57 | – |
| learned mitigator (this phase) | 0.662 | 7.0 | -1.93 | -9.6 | 25.1 | 0.71 | 34.8 | 9.7 | 2.0 | 6.5 | 2.19 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.716 | 101.7 | -2.66 | -17.6 | 32.1 | 0.70 | 46.0 | 13.9 | 3.4 | 15.5 | 2.00 | – |
| Butterworth command reducer only | 0.706 | 1.3 | -1.85 | -10.1 | 26.4 | 0.71 | 36.9 | 10.5 | 2.9 | 9.7 | 2.57 | – |
| learned: command history only | 0.656 | 1.0 | -1.90 | -8.5 | 19.5 | 0.71 | 27.1 | 7.6 | 3.4 | 7.8 | 2.57 | – |
| learned: decoder probs only | 0.669 | 0.9 | -1.89 | -9.1 | 37.8 | 0.73 | 51.3 | 13.5 | 2.0 | 8.2 | 1.55 | – |
| learned: probs + command (deployed) | 0.664 | 0.8 | -1.94 | -9.2 | 25.1 | 0.70 | 35.3 | 10.2 | 2.9 | 7.0 | 2.16 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S054.png)
