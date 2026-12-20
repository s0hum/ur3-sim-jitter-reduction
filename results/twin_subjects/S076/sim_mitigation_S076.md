# Sim-in-the-loop jitter mitigation - S076

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.285; probsonly bal. acc 0.302; cmdonly bal. acc 0.329
- output: hard, threshold 0, low-pass 1.50 Hz (0.75 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.024 | 149.1 | -3.09 | -17.5 | 23.7 | 0.33 | 66.4 | 42.7 | 11.7 | 30.8 | 1.25 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.978 | 31.4 | -2.44 | -13.3 | 20.0 | 0.33 | 56.4 | 36.4 | 19.0 | 20.1 | 1.45 | 0.0 |
| learned mitigator (this phase) | 0.859 | 41.4 | -2.96 | -15.7 | 10.4 | 0.37 | 29.2 | 18.7 | 21.5 | 18.4 | 1.79 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S076.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.027 | 197.7 | -3.15 | -17.9 | 23.7 | 0.33 | 66.4 | 42.7 | 11.7 | 30.8 | 1.25 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.978 | 41.6 | -2.44 | -13.5 | 20.0 | 0.33 | 56.6 | 36.5 | 19.0 | 20.1 | 1.44 | – |
| learned mitigator (this phase) | 0.859 | 54.7 | -3.10 | -15.9 | 10.5 | 0.37 | 29.3 | 18.8 | 21.5 | 18.4 | 1.78 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.024 | 160.4 | -3.08 | -17.4 | 23.7 | 0.33 | 66.4 | 42.7 | 11.7 | 30.8 | 1.25 | – |
| Butterworth command reducer only | 0.960 | 2.1 | -2.45 | -11.8 | 19.6 | 0.34 | 54.1 | 34.5 | 19.0 | 20.8 | 1.36 | – |
| learned: command history only | 1.016 | 5.4 | -2.76 | -13.2 | 25.3 | 0.36 | 65.8 | 40.5 | 15.6 | 17.2 | 1.41 | – |
| learned: decoder probs only | 1.102 | 5.4 | -2.55 | -11.5 | 27.9 | 0.32 | 85.0 | 57.1 | 17.1 | 17.2 | 0.95 | – |
| learned: probs + command (deployed) | 1.101 | 5.7 | -2.56 | -12.1 | 27.8 | 0.32 | 84.2 | 56.4 | 16.6 | 20.1 | 1.37 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S076.png)
