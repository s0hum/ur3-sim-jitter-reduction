# Sim-in-the-loop jitter mitigation - S005

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.191; probsonly bal. acc 0.204; cmdonly bal. acc 0.197
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.037 | 152.1 | -2.78 | -17.8 | 21.1 | 0.34 | 61.6 | 40.6 | 14.6 | 35.2 | 1.06 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.929 | 24.7 | -2.37 | -8.9 | 12.9 | 0.43 | 30.7 | 17.7 | 4.9 | 5.3 | 0.37 | 0.0 |
| learned mitigator (this phase) | 0.783 | 14.9 | -2.53 | -13.2 | 5.9 | 0.36 | 15.5 | 9.5 | 12.7 | 8.5 | 1.52 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S005.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.040 | 201.5 | -2.90 | -18.3 | 21.1 | 0.34 | 61.6 | 40.6 | 14.6 | 35.2 | 1.06 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.929 | 32.7 | -2.38 | -9.1 | 12.9 | 0.43 | 30.8 | 17.8 | 4.9 | 5.3 | 0.37 | – |
| learned mitigator (this phase) | 0.783 | 19.3 | -2.56 | -13.3 | 5.9 | 0.36 | 15.5 | 9.6 | 12.7 | 8.5 | 1.52 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.038 | 163.6 | -2.78 | -17.8 | 21.1 | 0.34 | 61.6 | 40.6 | 14.6 | 35.1 | 1.06 | – |
| Butterworth command reducer only | 0.956 | 2.1 | -2.40 | -11.4 | 19.4 | 0.37 | 52.1 | 32.7 | 20.0 | 20.1 | 0.93 | – |
| learned: command history only | 0.716 | 2.6 | -1.87 | -13.0 | 1.3 | 0.57 | 2.2 | 1.0 | 2.9 | 1.0 | 2.58 | – |
| learned: decoder probs only | 1.041 | 7.0 | -2.54 | -7.8 | 28.5 | 0.38 | 73.5 | 45.0 | 17.1 | 15.8 | 0.54 | – |
| learned: probs + command (deployed) | 0.785 | 5.2 | -2.44 | -12.6 | 6.6 | 0.35 | 16.9 | 10.2 | 12.2 | 8.2 | 1.75 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S005.png)
