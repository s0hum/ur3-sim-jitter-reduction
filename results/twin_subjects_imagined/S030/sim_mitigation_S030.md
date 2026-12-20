# Sim-in-the-loop jitter mitigation - S030

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.249; probsonly bal. acc 0.276; cmdonly bal. acc 0.232
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.012 | 128.2 | -2.82 | -17.4 | 21.3 | 0.34 | 65.7 | 44.4 | 10.4 | 28.6 | 1.56 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.948 | 23.3 | -2.11 | -10.4 | 9.5 | 0.22 | 40.8 | 31.3 | 6.2 | 9.9 | 2.83 | 0.0 |
| learned mitigator (this phase) | 0.962 | 41.4 | -3.08 | -15.3 | 19.6 | 0.37 | 53.2 | 33.6 | 31.3 | 30.8 | 1.09 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S030.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.014 | 169.9 | -2.88 | -17.9 | 21.3 | 0.34 | 65.7 | 44.4 | 10.4 | 28.6 | 1.56 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.948 | 30.9 | -2.11 | -10.5 | 9.5 | 0.22 | 40.8 | 31.3 | 6.2 | 9.9 | 2.83 | – |
| learned mitigator (this phase) | 0.963 | 54.3 | -3.09 | -15.7 | 19.6 | 0.37 | 53.1 | 33.5 | 31.3 | 30.8 | 1.09 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.012 | 137.9 | -2.82 | -17.4 | 21.3 | 0.34 | 65.7 | 44.4 | 10.4 | 28.6 | 1.56 | – |
| Butterworth command reducer only | 0.944 | 1.1 | -2.32 | -10.3 | 19.2 | 0.33 | 58.8 | 39.6 | 14.7 | 20.4 | 1.83 | – |
| learned: command history only | 1.007 | 11.7 | -2.59 | -14.6 | 19.5 | 0.33 | 64.7 | 45.2 | 37.5 | 45.4 | 1.64 | – |
| learned: decoder probs only | 1.096 | 5.6 | -2.48 | 1.1 | 36.9 | 0.42 | 87.0 | 50.1 | 14.2 | 8.2 | 0.00 | – |
| learned: probs + command (deployed) | 1.028 | 8.9 | -2.53 | -10.8 | 33.3 | 0.41 | 82.5 | 49.2 | 22.3 | 23.3 | 1.44 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S030.png)
