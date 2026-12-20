# Sim-in-the-loop jitter mitigation - S006

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.205; probsonly bal. acc 0.242; cmdonly bal. acc 0.215
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.012 | 145.2 | -3.41 | -15.9 | 12.4 | 0.30 | 56.7 | 44.2 | 9.8 | 29.1 | 0.25 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.933 | 28.4 | -2.22 | -11.5 | 9.4 | 0.29 | 42.8 | 33.4 | 5.9 | 7.3 | 1.24 | 0.0 |
| learned mitigator (this phase) | 0.730 | 4.5 | -3.62 | -12.7 | 2.2 | 0.46 | 7.8 | 5.6 | 9.3 | 4.6 | 1.68 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S006.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.015 | 192.4 | -3.43 | -18.0 | 12.4 | 0.30 | 56.7 | 44.2 | 9.8 | 29.1 | 0.25 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.933 | 37.7 | -2.22 | -11.7 | 9.4 | 0.29 | 42.9 | 33.5 | 5.9 | 7.3 | 1.24 | – |
| learned mitigator (this phase) | 0.730 | 4.6 | -3.62 | -12.7 | 2.2 | 0.46 | 7.8 | 5.6 | 9.3 | 4.6 | 1.68 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.013 | 156.1 | -3.41 | -15.9 | 12.4 | 0.30 | 56.7 | 44.2 | 9.8 | 29.1 | 0.25 | – |
| Butterworth command reducer only | 0.889 | 0.4 | -2.17 | -8.6 | 12.8 | 0.35 | 47.9 | 35.1 | 11.7 | 10.4 | 0.56 | – |
| learned: command history only | 1.211 | 11.8 | -2.73 | -13.0 | 13.8 | 0.15 | 92.5 | 78.7 | 34.1 | 41.2 | 1.43 | – |
| learned: decoder probs only | 0.784 | 4.0 | -2.59 | -12.3 | 1.4 | 0.42 | 17.4 | 15.9 | 9.3 | 1.7 | 1.24 | – |
| learned: probs + command (deployed) | 0.810 | 6.8 | -3.15 | -13.4 | 5.2 | 0.32 | 22.7 | 17.5 | 17.6 | 9.2 | 1.68 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S006.png)
