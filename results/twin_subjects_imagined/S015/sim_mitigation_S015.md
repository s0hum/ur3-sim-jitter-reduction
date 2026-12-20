# Sim-in-the-loop jitter mitigation - S015

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.428; probsonly bal. acc 0.450; cmdonly bal. acc 0.405
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.922 | 104.2 | -2.76 | -17.2 | 17.9 | 0.44 | 53.3 | 35.4 | 5.9 | 16.0 | 1.38 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.896 | 32.0 | -2.30 | -13.3 | 16.1 | 0.48 | 45.4 | 29.4 | 10.2 | 10.7 | 1.59 | 0.0 |
| learned mitigator (this phase) | 0.845 | 25.9 | -2.55 | -12.5 | 23.1 | 0.50 | 56.9 | 33.8 | 9.3 | 9.2 | 1.12 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S015.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.924 | 138.1 | -2.86 | -17.7 | 17.9 | 0.44 | 53.3 | 35.4 | 5.9 | 16.0 | 1.38 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.896 | 42.4 | -2.30 | -13.4 | 16.2 | 0.48 | 45.7 | 29.5 | 10.2 | 10.7 | 1.57 | – |
| learned mitigator (this phase) | 0.845 | 34.3 | -2.55 | -12.8 | 23.2 | 0.50 | 57.0 | 33.8 | 9.3 | 9.2 | 1.11 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.923 | 112.1 | -2.76 | -17.3 | 17.9 | 0.44 | 53.2 | 35.4 | 5.9 | 16.0 | 1.38 | – |
| Butterworth command reducer only | 0.885 | 1.4 | -2.42 | -10.5 | 17.0 | 0.47 | 48.1 | 31.1 | 11.7 | 11.4 | 1.10 | – |
| learned: command history only | 0.839 | 0.3 | -2.15 | -8.0 | 20.7 | 0.47 | 53.6 | 32.9 | 9.3 | 9.0 | 1.40 | – |
| learned: decoder probs only | 0.919 | 0.3 | -2.31 | -8.4 | 30.3 | 0.45 | 72.0 | 41.7 | 10.7 | 9.7 | 1.26 | – |
| learned: probs + command (deployed) | 0.917 | 0.4 | -2.28 | -8.5 | 29.6 | 0.45 | 71.0 | 41.4 | 10.2 | 9.7 | 1.34 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S015.png)
