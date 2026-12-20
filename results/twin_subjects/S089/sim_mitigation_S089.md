# Sim-in-the-loop jitter mitigation - S089

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 0.997)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.494; probsonly bal. acc 0.516; cmdonly bal. acc 0.444
- output: hard, threshold 0.6, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.868 | 120.9 | -2.79 | -17.5 | 20.8 | 0.41 | 49.5 | 28.7 | 6.4 | 19.4 | 2.50 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.837 | 29.5 | -2.21 | -13.5 | 17.9 | 0.42 | 40.2 | 22.3 | 15.3 | 13.6 | 0.98 | 0.0 |
| learned mitigator (this phase) | 0.742 | 24.5 | -2.15 | -12.4 | 21.0 | 0.48 | 38.1 | 17.1 | 2.5 | 6.5 | 1.51 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S089.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.871 | 160.2 | -2.91 | -17.8 | 20.8 | 0.41 | 49.5 | 28.7 | 6.4 | 19.4 | 2.50 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.837 | 39.1 | -2.22 | -13.6 | 18.1 | 0.42 | 40.6 | 22.5 | 15.3 | 13.6 | 0.97 | – |
| learned mitigator (this phase) | 0.741 | 32.4 | -2.15 | -12.7 | 21.0 | 0.48 | 38.2 | 17.2 | 2.5 | 6.5 | 1.51 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.869 | 130.0 | -2.79 | -17.5 | 20.8 | 0.41 | 49.5 | 28.7 | 6.4 | 19.4 | 2.50 | – |
| Butterworth command reducer only | 0.825 | 1.7 | -2.10 | -11.3 | 17.8 | 0.42 | 39.6 | 21.8 | 14.8 | 13.3 | 1.03 | – |
| learned: command history only | 0.776 | 0.6 | -2.03 | -9.1 | 12.0 | 0.40 | 24.7 | 12.7 | 5.4 | 6.1 | 2.58 | – |
| learned: decoder probs only | 0.779 | 0.7 | -1.85 | -9.3 | 22.0 | 0.44 | 48.7 | 26.7 | 2.0 | 4.8 | 1.04 | – |
| learned: probs + command (deployed) | 0.800 | 0.7 | -1.99 | -9.8 | 22.1 | 0.42 | 54.8 | 32.6 | 4.9 | 7.0 | 1.47 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S089.png)
