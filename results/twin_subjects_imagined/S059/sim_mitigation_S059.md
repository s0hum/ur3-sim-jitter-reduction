# Sim-in-the-loop jitter mitigation - S059

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.178; probsonly bal. acc 0.190; cmdonly bal. acc 0.200
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.990 | 125.6 | -2.93 | -17.6 | 12.4 | 0.27 | 48.5 | 36.1 | 9.3 | 22.5 | 0.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.923 | 31.7 | -2.30 | -12.1 | 10.2 | 0.29 | 35.0 | 24.8 | 12.2 | 10.9 | 0.77 | 0.0 |
| learned mitigator (this phase) | 0.712 | 1.7 | -1.47 | -13.2 | 0.0 | 0.12 | 0.8 | 0.8 | 0.0 | 0.5 | 2.66 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S059.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.993 | 166.5 | -2.93 | -17.9 | 12.4 | 0.27 | 48.5 | 36.1 | 9.3 | 22.5 | 0.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.923 | 42.0 | -2.30 | -12.2 | 10.2 | 0.29 | 35.2 | 25.0 | 12.2 | 10.9 | 0.77 | – |
| learned mitigator (this phase) | 0.712 | 1.8 | -1.48 | -13.1 | 0.0 | 0.12 | 0.8 | 0.8 | 0.0 | 0.5 | 2.66 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.991 | 135.1 | -2.94 | -17.6 | 12.4 | 0.27 | 48.5 | 36.1 | 9.3 | 22.5 | 0.75 | – |
| Butterworth command reducer only | 0.932 | 1.8 | -2.51 | -11.4 | 11.1 | 0.29 | 39.2 | 28.1 | 15.6 | 16.5 | 0.73 | – |
| learned: command history only | 0.709 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.717 | 2.2 | -2.03 | -13.3 | 0.0 | 0.00 | 1.4 | 1.4 | 0.5 | 0.5 | – | – |
| learned: probs + command (deployed) | 0.736 | 2.3 | -2.45 | -13.0 | 2.6 | 0.35 | 7.9 | 5.3 | 1.5 | 0.7 | 1.60 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S059.png)
