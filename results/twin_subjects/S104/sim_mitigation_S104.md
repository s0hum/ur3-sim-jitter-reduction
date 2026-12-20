# Sim-in-the-loop jitter mitigation - S104

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.314; probsonly bal. acc 0.333; cmdonly bal. acc 0.261
- output: hard, threshold 0, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.767 | 98.5 | -4.00 | -17.7 | 25.9 | 0.65 | 43.2 | 17.3 | 12.2 | 15.8 | 1.01 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.752 | 20.7 | -2.61 | -12.1 | 24.1 | 0.65 | 39.4 | 15.3 | 7.3 | 10.4 | 1.26 | 0.0 |
| learned mitigator (this phase) | 0.909 | 25.0 | -2.24 | -11.0 | 33.5 | 0.50 | 66.3 | 32.8 | 10.2 | 10.2 | 1.48 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S104.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.769 | 130.6 | -4.05 | -18.3 | 25.9 | 0.65 | 43.2 | 17.3 | 12.2 | 15.8 | 1.01 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.752 | 27.4 | -2.60 | -12.3 | 24.2 | 0.65 | 39.6 | 15.4 | 7.3 | 10.4 | 1.25 | – |
| learned mitigator (this phase) | 0.909 | 33.1 | -2.24 | -11.2 | 33.5 | 0.50 | 66.3 | 32.8 | 10.7 | 10.2 | 1.48 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.768 | 105.9 | -4.01 | -17.8 | 25.9 | 0.65 | 43.2 | 17.3 | 12.2 | 15.8 | 1.01 | – |
| Butterworth command reducer only | 0.739 | 1.4 | -2.35 | -10.8 | 24.7 | 0.65 | 40.3 | 15.6 | 7.8 | 9.9 | 1.15 | – |
| learned: command history only | 1.003 | 0.4 | -2.26 | -2.0 | 43.1 | 0.50 | 87.3 | 44.2 | 12.7 | 9.9 | 1.08 | – |
| learned: decoder probs only | 0.903 | 0.4 | -2.13 | -7.6 | 48.7 | 0.62 | 78.4 | 29.7 | 11.2 | 9.0 | 1.18 | – |
| learned: probs + command (deployed) | 0.907 | 0.4 | -2.01 | -8.3 | 48.0 | 0.62 | 78.3 | 30.2 | 7.8 | 7.5 | 1.44 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S104.png)
