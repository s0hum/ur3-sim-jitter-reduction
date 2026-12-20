# Sim-in-the-loop jitter mitigation - S041

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.418; probsonly bal. acc 0.444; cmdonly bal. acc 0.398
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.883 | 103.1 | -2.18 | -17.0 | 11.6 | 0.37 | 33.8 | 22.2 | 8.1 | 15.6 | 1.12 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.872 | 26.9 | -1.91 | -12.9 | 7.2 | 0.25 | 27.2 | 20.0 | 7.6 | 7.0 | 2.41 | 0.0 |
| learned mitigator (this phase) | 0.727 | 12.5 | -1.61 | -12.0 | 0.3 | 0.11 | 1.5 | 1.3 | 1.9 | 0.5 | 2.40 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S041.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.884 | 136.6 | -2.47 | -17.5 | 11.6 | 0.37 | 33.8 | 22.2 | 8.1 | 15.6 | 1.12 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.872 | 35.6 | -1.91 | -13.1 | 7.3 | 0.25 | 27.3 | 20.0 | 7.6 | 7.0 | 2.40 | – |
| learned mitigator (this phase) | 0.727 | 16.5 | -1.64 | -11.6 | 0.3 | 0.11 | 1.5 | 1.3 | 1.9 | 0.5 | 2.40 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.883 | 110.9 | -2.17 | -17.0 | 11.6 | 0.37 | 33.8 | 22.2 | 8.1 | 15.6 | 1.12 | – |
| Butterworth command reducer only | 0.860 | 1.4 | -2.02 | -10.9 | 9.3 | 0.34 | 30.3 | 21.0 | 13.3 | 11.1 | 1.67 | – |
| learned: command history only | 0.779 | 0.2 | -1.82 | -7.7 | 6.7 | 0.32 | 17.3 | 10.7 | 4.7 | 0.0 | 0.77 | – |
| learned: decoder probs only | 1.164 | 0.1 | -2.25 | 9.3 | 19.3 | 0.23 | 86.3 | 67.0 | 2.8 | 0.2 | 0.00 | – |
| learned: probs + command (deployed) | 1.106 | 0.2 | -2.30 | -5.1 | 14.6 | 0.22 | 73.3 | 58.7 | 4.3 | 0.5 | 0.00 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S041.png)
