# Sim-in-the-loop jitter mitigation - S107

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.228; probsonly bal. acc 0.215; cmdonly bal. acc 0.213
- output: hard, threshold 0, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.999 | 118.7 | -2.93 | -15.7 | 17.2 | 0.28 | 59.5 | 42.4 | 10.3 | 21.5 | 1.37 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.897 | 20.1 | -2.31 | -10.4 | 11.7 | 0.33 | 36.7 | 25.0 | 7.5 | 6.9 | 1.20 | 0.0 |
| learned mitigator (this phase) | 0.946 | 21.7 | -2.42 | -11.1 | 19.3 | 0.34 | 55.3 | 36.0 | 12.6 | 16.9 | 0.39 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S107.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.001 | 157.4 | -3.15 | -18.1 | 17.2 | 0.28 | 59.5 | 42.4 | 10.3 | 21.5 | 1.37 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.897 | 26.7 | -2.31 | -10.6 | 11.7 | 0.33 | 36.7 | 25.0 | 7.5 | 6.9 | 1.20 | – |
| learned mitigator (this phase) | 0.946 | 28.8 | -2.42 | -11.1 | 19.3 | 0.34 | 55.2 | 35.9 | 12.6 | 16.9 | 0.39 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.999 | 127.7 | -2.93 | -15.6 | 17.2 | 0.28 | 59.5 | 42.4 | 10.3 | 21.5 | 1.37 | – |
| Butterworth command reducer only | 0.932 | 1.0 | -2.46 | -9.6 | 15.4 | 0.29 | 52.5 | 37.0 | 12.6 | 15.5 | 1.45 | – |
| learned: command history only | 1.132 | 1.1 | -2.44 | -8.7 | 19.8 | 0.23 | 85.3 | 65.5 | 11.7 | 20.5 | 0.69 | – |
| learned: decoder probs only | 1.018 | 0.9 | -2.68 | -7.6 | 21.4 | 0.30 | 72.0 | 50.6 | 13.5 | 15.3 | 0.17 | – |
| learned: probs + command (deployed) | 1.039 | 1.0 | -2.58 | -8.8 | 18.4 | 0.27 | 69.1 | 50.7 | 14.5 | 17.2 | 0.43 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S107.png)
