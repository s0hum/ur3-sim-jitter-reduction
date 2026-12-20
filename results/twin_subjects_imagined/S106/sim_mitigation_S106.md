# Sim-in-the-loop jitter mitigation - S106

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.209; probsonly bal. acc 0.209; cmdonly bal. acc 0.202
- output: hard, threshold 0, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.953 | 109.9 | -2.96 | -17.1 | 11.4 | 0.21 | 52.7 | 41.4 | 7.5 | 20.3 | 2.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.929 | 24.8 | -2.22 | -12.0 | 8.2 | 0.20 | 41.3 | 33.1 | 10.3 | 12.2 | 2.65 | 0.0 |
| learned mitigator (this phase) | 0.871 | 28.1 | -2.34 | -11.7 | 23.0 | 0.42 | 55.4 | 32.4 | 10.7 | 17.9 | 1.60 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S106.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.955 | 145.6 | -3.22 | -17.7 | 11.4 | 0.21 | 52.7 | 41.4 | 7.5 | 20.3 | 2.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.929 | 32.8 | -2.22 | -12.2 | 8.3 | 0.20 | 41.6 | 33.3 | 8.4 | 12.2 | 2.63 | – |
| learned mitigator (this phase) | 0.871 | 37.3 | -2.36 | -11.9 | 23.0 | 0.42 | 55.4 | 32.4 | 11.2 | 17.9 | 1.46 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.953 | 118.2 | -2.97 | -17.0 | 11.4 | 0.21 | 52.7 | 41.4 | 7.5 | 20.3 | 2.00 | – |
| Butterworth command reducer only | 0.913 | 1.6 | -2.05 | -10.8 | 9.4 | 0.21 | 44.5 | 35.2 | 8.9 | 14.3 | 2.33 | – |
| learned: command history only | 0.858 | 1.1 | -2.11 | -9.4 | 15.9 | 0.38 | 44.2 | 28.4 | 11.7 | 17.4 | 2.00 | – |
| learned: decoder probs only | 1.002 | 1.0 | -2.13 | -10.0 | 23.1 | 0.33 | 72.0 | 48.9 | 8.4 | 11.7 | 1.62 | – |
| learned: probs + command (deployed) | 0.962 | 1.1 | -2.19 | -9.7 | 24.0 | 0.36 | 68.9 | 44.9 | 14.0 | 16.7 | 2.20 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S106.png)
