# Sim-in-the-loop jitter mitigation - S096

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.193; probsonly bal. acc 0.211; cmdonly bal. acc 0.242
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.073 | 144.6 | -2.87 | -15.6 | 19.7 | 0.27 | 71.6 | 51.9 | 15.9 | 34.4 | 0.63 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 1.008 | 24.2 | -2.34 | -9.1 | 12.8 | 0.21 | 56.6 | 43.8 | 7.9 | 7.6 | 2.38 | 0.0 |
| learned mitigator (this phase) | 0.822 | 10.7 | -1.95 | -12.4 | 3.3 | 0.12 | 21.1 | 17.9 | 3.7 | 3.6 | 0.00 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S096.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.076 | 191.8 | -2.88 | -18.2 | 19.7 | 0.27 | 71.6 | 51.9 | 15.9 | 34.4 | 0.63 | – |
| Butterworth reducer + decision filter (Phase 5) | 1.008 | 32.1 | -2.34 | -9.2 | 12.8 | 0.21 | 56.6 | 43.8 | 7.9 | 7.6 | 2.38 | – |
| learned mitigator (this phase) | 0.822 | 13.9 | -1.96 | -12.5 | 3.3 | 0.12 | 21.1 | 17.9 | 3.7 | 3.6 | 0.00 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.074 | 155.6 | -2.87 | -15.6 | 19.7 | 0.27 | 71.6 | 51.9 | 15.9 | 34.4 | 0.63 | – |
| Butterworth command reducer only | 0.991 | 0.5 | -2.30 | -8.3 | 15.6 | 0.24 | 62.3 | 46.7 | 15.4 | 15.0 | 1.26 | – |
| learned: command history only | 1.130 | 11.1 | -2.70 | -14.3 | 14.7 | 0.20 | 75.2 | 60.5 | 30.3 | 41.0 | 1.61 | – |
| learned: decoder probs only | 1.191 | 8.1 | -2.54 | -11.2 | 18.6 | 0.19 | 96.6 | 78.1 | 14.9 | 21.5 | 1.13 | – |
| learned: probs + command (deployed) | 0.869 | 3.5 | -1.90 | -12.2 | 3.8 | 0.12 | 28.6 | 24.8 | 4.2 | 3.8 | 1.40 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S096.png)
