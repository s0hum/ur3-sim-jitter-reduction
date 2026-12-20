# Sim-in-the-loop jitter mitigation - S056

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.527; probsonly bal. acc 0.519; cmdonly bal. acc 0.496
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.999 | 128.1 | -2.61 | -17.3 | 21.6 | 0.30 | 60.2 | 38.6 | 12.2 | 22.5 | 0.74 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.938 | 31.1 | -2.83 | -12.0 | 16.7 | 0.30 | 41.8 | 25.1 | 8.8 | 8.5 | 1.34 | 0.0 |
| learned mitigator (this phase) | 0.866 | 30.8 | -2.57 | -12.3 | 19.5 | 0.35 | 42.7 | 23.3 | 10.7 | 7.8 | 1.86 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S056.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.002 | 169.8 | -2.77 | -17.9 | 21.6 | 0.30 | 60.2 | 38.6 | 12.2 | 22.5 | 0.74 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.939 | 41.2 | -2.82 | -12.1 | 16.8 | 0.30 | 41.9 | 25.2 | 8.8 | 8.5 | 1.32 | – |
| learned mitigator (this phase) | 0.866 | 40.9 | -2.58 | -12.6 | 19.5 | 0.35 | 42.8 | 23.3 | 10.7 | 7.8 | 1.86 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.000 | 137.8 | -2.61 | -17.2 | 21.6 | 0.30 | 60.2 | 38.5 | 12.2 | 22.5 | 0.74 | – |
| Butterworth command reducer only | 0.952 | 1.8 | -2.36 | -11.2 | 19.1 | 0.30 | 52.6 | 33.5 | 16.1 | 14.1 | 0.90 | – |
| learned: command history only | 0.901 | 0.4 | -2.28 | -8.4 | 16.7 | 0.33 | 41.5 | 24.8 | 8.3 | 7.5 | 1.90 | – |
| learned: decoder probs only | 0.997 | 0.3 | -2.58 | -8.5 | 16.4 | 0.25 | 54.2 | 37.8 | 9.3 | 7.8 | 1.26 | – |
| learned: probs + command (deployed) | 0.993 | 0.3 | -2.17 | -8.5 | 19.8 | 0.29 | 58.8 | 39.0 | 9.8 | 6.5 | 1.54 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S056.png)
