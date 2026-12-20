# Sim-in-the-loop jitter mitigation - S050

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.166; probsonly bal. acc 0.172; cmdonly bal. acc 0.196
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.857 | 127.1 | -2.79 | -17.6 | 11.1 | 0.33 | 36.2 | 25.0 | 9.8 | 23.8 | 2.12 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.820 | 27.5 | -2.10 | -13.3 | 10.0 | 0.35 | 27.5 | 17.5 | 9.3 | 13.1 | 2.29 | 0.0 |
| learned mitigator (this phase) | 0.727 | 11.1 | -2.06 | -14.2 | 3.4 | 0.58 | 8.0 | 4.5 | 2.0 | 5.1 | 0.74 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S050.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.859 | 168.4 | -2.95 | -18.0 | 11.1 | 0.33 | 36.2 | 25.0 | 9.8 | 23.8 | 2.12 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.820 | 36.5 | -2.09 | -13.5 | 10.1 | 0.35 | 27.8 | 17.7 | 9.3 | 13.1 | 2.27 | – |
| learned mitigator (this phase) | 0.727 | 14.4 | -2.24 | -14.3 | 3.5 | 0.58 | 8.0 | 4.5 | 2.0 | 5.1 | 0.74 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.857 | 136.7 | -2.78 | -17.6 | 11.1 | 0.33 | 36.2 | 25.0 | 9.8 | 23.8 | 2.12 | – |
| Butterworth command reducer only | 0.819 | 3.1 | -2.65 | -12.3 | 8.9 | 0.33 | 27.9 | 19.0 | 15.1 | 18.2 | 2.42 | – |
| learned: command history only | 0.713 | 1.7 | -1.51 | -12.7 | 0.2 | 0.18 | 0.9 | 0.6 | 0.0 | 0.0 | 2.18 | – |
| learned: decoder probs only | 0.879 | 4.6 | -2.05 | -11.0 | 24.8 | 0.34 | 47.2 | 22.4 | 6.3 | 2.9 | 0.56 | – |
| learned: probs + command (deployed) | 0.877 | 4.6 | -2.18 | -7.3 | 23.9 | 0.39 | 44.0 | 20.1 | 7.8 | 4.1 | 0.86 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S050.png)
