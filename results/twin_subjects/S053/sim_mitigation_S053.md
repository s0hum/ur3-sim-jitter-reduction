# Sim-in-the-loop jitter mitigation - S053

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.238; probsonly bal. acc 0.221; cmdonly bal. acc 0.194
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.979 | 152.5 | -2.73 | -17.4 | 32.0 | 0.53 | 60.0 | 27.9 | 11.2 | 33.9 | 0.80 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.910 | 28.5 | -2.37 | -13.0 | 28.5 | 0.58 | 49.0 | 20.5 | 15.6 | 16.7 | 1.07 | 0.0 |
| learned mitigator (this phase) | 1.002 | 20.5 | -2.72 | -13.7 | 9.6 | 0.20 | 44.5 | 34.9 | 15.6 | 11.9 | 0.68 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S053.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.983 | 202.0 | -2.82 | -17.7 | 32.0 | 0.53 | 60.0 | 27.9 | 11.2 | 33.9 | 0.80 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.911 | 37.8 | -2.37 | -13.2 | 28.6 | 0.58 | 49.2 | 20.6 | 15.6 | 16.7 | 1.06 | – |
| learned mitigator (this phase) | 1.002 | 26.6 | -2.75 | -13.9 | 9.6 | 0.20 | 44.5 | 35.0 | 15.6 | 11.9 | 0.68 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.980 | 164.0 | -2.73 | -17.3 | 32.0 | 0.53 | 60.0 | 27.9 | 11.2 | 33.9 | 0.80 | – |
| Butterworth command reducer only | 0.890 | 2.2 | -2.42 | -11.4 | 29.5 | 0.58 | 50.7 | 21.2 | 21.5 | 22.3 | 1.06 | – |
| learned: command history only | 0.713 | 1.5 | -1.53 | -12.3 | 1.8 | 0.79 | 2.3 | 0.5 | 3.4 | 0.0 | 1.35 | – |
| learned: decoder probs only | 1.058 | 7.5 | -2.53 | -12.9 | 15.4 | 0.25 | 58.3 | 42.9 | 16.1 | 15.5 | 1.08 | – |
| learned: probs + command (deployed) | 1.060 | 7.7 | -2.50 | -13.2 | 12.4 | 0.20 | 56.7 | 44.2 | 21.0 | 17.9 | 0.76 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S053.png)
