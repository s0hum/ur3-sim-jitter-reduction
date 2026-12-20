# Sim-in-the-loop jitter mitigation - S084

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.261; probsonly bal. acc 0.241; cmdonly bal. acc 0.261
- output: soft, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.906 | 121.3 | -3.21 | -17.8 | 16.9 | 0.34 | 46.3 | 29.4 | 12.2 | 21.1 | 0.93 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.854 | 20.9 | -2.21 | -11.9 | 16.5 | 0.40 | 37.5 | 21.0 | 8.3 | 9.0 | 0.29 | 0.0 |
| learned mitigator (this phase) | 0.832 | 7.6 | -2.16 | -9.4 | 1.6 | 0.13 | 12.1 | 10.5 | 9.3 | 4.6 | 0.85 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S084.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.909 | 160.9 | -3.32 | -18.2 | 16.9 | 0.34 | 46.3 | 29.4 | 12.2 | 21.1 | 0.93 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.854 | 27.7 | -2.21 | -12.1 | 16.6 | 0.40 | 37.6 | 21.0 | 8.3 | 9.0 | 0.29 | – |
| learned mitigator (this phase) | 0.832 | 10.0 | -2.15 | -9.4 | 1.7 | 0.13 | 12.1 | 10.5 | 9.3 | 4.6 | 0.84 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.907 | 130.5 | -3.21 | -17.9 | 16.8 | 0.34 | 46.2 | 29.4 | 12.2 | 21.1 | 0.93 | – |
| Butterworth command reducer only | 0.853 | 1.7 | -2.32 | -11.3 | 15.2 | 0.36 | 39.4 | 24.3 | 12.7 | 12.6 | 1.36 | – |
| learned: command history only | 0.743 | 0.2 | -2.28 | -8.4 | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.843 | 0.2 | -2.26 | -7.1 | 0.1 | 0.01 | 13.9 | 13.8 | 4.4 | 2.9 | 0.04 | – |
| learned: probs + command (deployed) | 0.866 | 0.3 | -2.28 | -7.8 | 1.0 | 0.06 | 15.4 | 14.4 | 9.3 | 5.3 | 0.89 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S084.png)
