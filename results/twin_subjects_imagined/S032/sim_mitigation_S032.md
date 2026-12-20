# Sim-in-the-loop jitter mitigation - S032

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.449; probsonly bal. acc 0.443; cmdonly bal. acc 0.466
- output: hard, threshold 0.4, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.810 | 103.3 | -2.76 | -inf | 11.9 | 0.26 | 45.6 | 33.8 | 3.7 | 18.4 | 1.56 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.793 | 21.2 | -2.19 | -12.3 | 8.1 | 0.24 | 32.6 | 24.5 | 3.7 | 8.6 | 3.01 | 0.0 |
| learned mitigator (this phase) | 0.768 | 15.7 | -1.98 | -10.8 | 6.2 | 0.22 | 25.5 | 19.3 | 3.3 | 5.2 | 2.10 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S032.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.812 | 136.8 | -2.93 | -18.2 | 11.9 | 0.26 | 45.6 | 33.8 | 3.7 | 18.4 | 1.56 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.793 | 28.1 | -2.20 | -12.5 | 8.2 | 0.24 | 33.0 | 24.8 | 3.7 | 8.6 | 2.99 | – |
| learned mitigator (this phase) | 0.768 | 20.8 | -2.00 | -10.6 | 6.1 | 0.22 | 25.4 | 19.2 | 3.3 | 5.2 | 2.10 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.811 | 111.1 | -2.76 | -inf | 11.9 | 0.26 | 45.6 | 33.8 | 3.7 | 18.4 | 1.56 | – |
| Butterworth command reducer only | 0.795 | 1.7 | -2.13 | -10.8 | 9.5 | 0.26 | 36.7 | 27.3 | 3.7 | 8.6 | 1.70 | – |
| learned: command history only | 0.774 | 0.7 | -1.87 | -9.0 | 7.5 | 0.25 | 30.0 | 22.5 | 3.7 | 5.7 | 1.86 | – |
| learned: decoder probs only | 0.818 | 0.8 | -1.95 | -9.1 | 16.2 | 0.30 | 52.5 | 36.3 | 3.7 | 6.4 | 1.68 | – |
| learned: probs + command (deployed) | 0.804 | 0.7 | -2.01 | -8.9 | 13.1 | 0.32 | 40.9 | 27.8 | 5.6 | 6.9 | 1.94 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S032.png)
