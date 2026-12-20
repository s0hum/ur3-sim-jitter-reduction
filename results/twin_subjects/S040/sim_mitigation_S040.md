# Sim-in-the-loop jitter mitigation - S040

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.182; probsonly bal. acc 0.175; cmdonly bal. acc 0.268
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.844 | 94.9 | -3.87 | -17.4 | 5.6 | 0.14 | 28.3 | 22.7 | 10.2 | 14.5 | 1.13 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.828 | 22.8 | -2.01 | -12.4 | 4.3 | 0.15 | 22.1 | 17.8 | 8.8 | 8.2 | 1.26 | 0.0 |
| learned mitigator (this phase) | 1.016 | 47.8 | -2.87 | -15.4 | 14.6 | 0.23 | 64.6 | 50.0 | 19.0 | 28.6 | 1.47 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S040.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.846 | 125.8 | -4.44 | -18.1 | 5.6 | 0.14 | 28.3 | 22.7 | 10.2 | 14.5 | 1.13 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.828 | 30.2 | -2.02 | -12.6 | 4.3 | 0.15 | 22.3 | 17.9 | 8.8 | 8.2 | 1.25 | – |
| learned mitigator (this phase) | 1.017 | 63.0 | -2.89 | -15.8 | 14.6 | 0.23 | 64.6 | 50.0 | 19.5 | 28.6 | 1.47 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.844 | 102.1 | -3.86 | -17.5 | 5.6 | 0.14 | 28.3 | 22.7 | 10.2 | 14.5 | 1.13 | – |
| Butterworth command reducer only | 0.832 | 1.7 | -2.18 | -11.0 | 4.3 | 0.14 | 23.5 | 19.1 | 8.8 | 8.5 | 1.14 | – |
| learned: command history only | 1.141 | 7.1 | -2.62 | -11.6 | 18.8 | 0.21 | 88.5 | 69.7 | 13.7 | 21.3 | 1.03 | – |
| learned: decoder probs only | 0.941 | 6.4 | -2.62 | -12.6 | 11.9 | 0.27 | 52.3 | 40.4 | 11.2 | 12.8 | 1.39 | – |
| learned: probs + command (deployed) | 1.139 | 8.4 | -2.54 | -11.4 | 24.2 | 0.26 | 92.7 | 68.6 | 11.2 | 24.2 | 0.98 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S040.png)
