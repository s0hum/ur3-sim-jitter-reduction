# Sim-in-the-loop jitter mitigation - S037

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.209; probsonly bal. acc 0.233; cmdonly bal. acc 0.183
- output: hard, threshold 0, low-pass 1.50 Hz (0.75 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.980 | 136.8 | -2.55 | -17.5 | 19.8 | 0.30 | 57.7 | 37.9 | 12.2 | 29.3 | 0.50 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.930 | 25.9 | -1.91 | -9.8 | 9.1 | 0.24 | 35.9 | 26.8 | 5.4 | 6.5 | 1.21 | 0.0 |
| learned mitigator (this phase) | 0.925 | 27.0 | -2.71 | -14.3 | 12.5 | 0.36 | 47.2 | 34.7 | 16.1 | 12.1 | 0.13 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S037.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.982 | 181.3 | -2.73 | -18.0 | 19.8 | 0.30 | 57.7 | 37.9 | 12.2 | 29.3 | 0.50 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.930 | 34.4 | -1.91 | -9.9 | 9.1 | 0.24 | 35.8 | 26.7 | 5.4 | 6.5 | 1.21 | – |
| learned mitigator (this phase) | 0.925 | 35.6 | -2.76 | -14.4 | 12.5 | 0.36 | 47.3 | 34.7 | 16.1 | 12.1 | 0.13 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.980 | 147.1 | -2.55 | -17.5 | 19.8 | 0.30 | 57.7 | 37.9 | 12.2 | 29.3 | 0.50 | – |
| Butterworth command reducer only | 0.910 | 0.4 | -2.09 | -8.4 | 16.4 | 0.31 | 46.9 | 30.5 | 10.2 | 10.9 | 0.69 | – |
| learned: command history only | 0.709 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 1.078 | 5.3 | -2.49 | -9.2 | 30.0 | 0.35 | 85.8 | 55.8 | 15.1 | 16.2 | 0.15 | – |
| learned: probs + command (deployed) | 1.087 | 5.5 | -2.52 | -10.4 | 32.0 | 0.36 | 90.4 | 58.4 | 17.6 | 21.8 | 0.07 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S037.png)
