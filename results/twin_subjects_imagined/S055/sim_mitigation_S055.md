# Sim-in-the-loop jitter mitigation - S055

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.252; probsonly bal. acc 0.236; cmdonly bal. acc 0.190
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.812 | 119.8 | -2.41 | -17.3 | 27.0 | 0.56 | 45.8 | 18.8 | 9.8 | 24.7 | 0.94 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.723 | 20.6 | -1.93 | -11.9 | 21.8 | 0.68 | 31.5 | 9.7 | 4.9 | 7.0 | 1.56 | 0.0 |
| learned mitigator (this phase) | 0.823 | 24.8 | -2.57 | -14.6 | 5.4 | 0.16 | 26.7 | 21.3 | 8.3 | 10.4 | 0.93 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S055.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.815 | 158.8 | -2.61 | -18.0 | 27.0 | 0.56 | 45.8 | 18.8 | 9.8 | 24.7 | 0.94 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.723 | 27.2 | -1.94 | -12.1 | 22.0 | 0.68 | 31.8 | 9.8 | 4.9 | 7.0 | 1.54 | – |
| learned mitigator (this phase) | 0.824 | 32.6 | -2.61 | -14.8 | 5.4 | 0.16 | 26.8 | 21.4 | 8.3 | 10.4 | 0.93 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.813 | 128.9 | -2.41 | -17.3 | 27.0 | 0.56 | 45.8 | 18.8 | 9.8 | 24.7 | 0.94 | – |
| Butterworth command reducer only | 0.762 | 1.7 | -2.01 | -11.0 | 23.1 | 0.56 | 39.5 | 16.3 | 11.7 | 13.3 | 1.33 | – |
| learned: command history only | 0.709 | 3.0 | -1.68 | -12.7 | 4.4 | 0.78 | 5.7 | 1.3 | 3.4 | 2.9 | 1.78 | – |
| learned: decoder probs only | 0.828 | 5.5 | -2.18 | -12.9 | 6.9 | 0.25 | 30.1 | 23.2 | 6.8 | 9.0 | 2.62 | – |
| learned: probs + command (deployed) | 0.842 | 7.5 | -2.22 | -13.4 | 8.4 | 0.23 | 37.1 | 28.7 | 10.2 | 14.3 | 2.34 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S055.png)
