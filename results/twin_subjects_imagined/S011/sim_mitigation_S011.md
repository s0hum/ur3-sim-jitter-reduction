# Sim-in-the-loop jitter mitigation - S011

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.175; probsonly bal. acc 0.183; cmdonly bal. acc 0.194
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.828 | 81.3 | -3.47 | -17.4 | 10.1 | 0.32 | 20.0 | 9.9 | 9.3 | 14.5 | 0.12 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.760 | 15.3 | -1.70 | -12.3 | 1.7 | 0.15 | 7.9 | 6.2 | 2.0 | 1.7 | 0.37 | 0.0 |
| learned mitigator (this phase) | 0.709 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S011.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.830 | 107.7 | -3.66 | -18.0 | 10.1 | 0.32 | 20.0 | 9.9 | 9.3 | 14.5 | 0.12 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.760 | 20.2 | -1.68 | -12.5 | 1.7 | 0.15 | 8.0 | 6.3 | 2.0 | 1.7 | 0.36 | – |
| learned mitigator (this phase) | 0.709 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.829 | 87.4 | -3.46 | -17.5 | 10.1 | 0.32 | 20.0 | 9.9 | 9.3 | 14.5 | 0.12 | – |
| Butterworth command reducer only | 0.801 | 2.0 | -3.06 | -11.9 | 9.2 | 0.36 | 18.4 | 9.2 | 15.1 | 11.6 | 0.30 | – |
| learned: command history only | 0.709 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.709 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: probs + command (deployed) | 0.940 | 3.1 | -2.05 | -1.0 | 0.2 | 0.04 | 38.8 | 38.5 | 6.3 | 0.0 | 3.12 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S011.png)
