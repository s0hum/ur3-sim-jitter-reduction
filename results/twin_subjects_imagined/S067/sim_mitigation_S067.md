# Sim-in-the-loop jitter mitigation - S067

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.363; probsonly bal. acc 0.417; cmdonly bal. acc 0.312
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.774 | 69.6 | -2.73 | -17.2 | 1.9 | 0.25 | 11.4 | 9.5 | 4.9 | 6.8 | 2.50 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.712 | 12.0 | -1.67 | -9.3 | 4.2 | 0.50 | 7.9 | 3.7 | 1.0 | 1.0 | 0.14 | 0.0 |
| learned mitigator (this phase) | 0.724 | 1.4 | -2.35 | -6.7 | 0.0 | 0.00 | 0.8 | 0.8 | 0.0 | 0.0 | – | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S067.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.775 | 92.3 | -3.32 | -17.8 | 1.9 | 0.25 | 11.4 | 9.5 | 4.9 | 6.8 | 2.50 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.712 | 15.8 | -1.68 | -9.5 | 4.2 | 0.50 | 7.9 | 3.7 | 1.0 | 1.0 | 0.14 | – |
| learned mitigator (this phase) | 0.724 | 1.9 | -2.35 | -6.7 | 0.0 | 0.00 | 0.9 | 0.9 | 0.0 | 0.0 | – | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.774 | 74.9 | -2.74 | -17.2 | 1.9 | 0.25 | 11.4 | 9.5 | 4.9 | 6.8 | 2.50 | – |
| Butterworth command reducer only | 0.731 | 0.2 | -1.74 | -10.0 | 1.9 | 0.35 | 8.5 | 6.5 | 1.5 | 1.5 | 0.07 | – |
| learned: command history only | 0.711 | 0.0 | -2.34 | 13.1 | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.733 | 0.0 | -2.28 | -3.4 | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: probs + command (deployed) | 0.749 | 0.1 | -2.23 | -4.7 | 0.0 | 0.00 | 1.4 | 1.4 | 1.0 | 0.0 | – | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S067.png)
