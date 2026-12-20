# Sim-in-the-loop jitter mitigation - S016

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.368; probsonly bal. acc 0.350; cmdonly bal. acc 0.210
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.004 | 142.9 | -2.70 | -17.4 | 19.9 | 0.29 | 69.0 | 49.1 | 12.7 | 33.0 | 1.50 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.924 | 20.5 | -2.12 | -8.3 | 9.6 | 0.19 | 48.7 | 39.1 | 5.9 | 7.3 | 0.97 | 0.0 |
| learned mitigator (this phase) | 0.807 | 7.9 | -1.90 | -9.2 | 11.2 | 0.47 | 23.7 | 12.6 | 8.8 | 6.3 | 1.36 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S016.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.007 | 189.6 | -2.83 | -18.1 | 19.9 | 0.29 | 69.0 | 49.1 | 12.7 | 33.0 | 1.50 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.924 | 27.1 | -2.12 | -8.5 | 9.6 | 0.19 | 48.6 | 39.0 | 5.9 | 7.3 | 0.97 | – |
| learned mitigator (this phase) | 0.807 | 10.4 | -1.90 | -9.3 | 11.2 | 0.47 | 23.7 | 12.6 | 8.8 | 6.3 | 1.36 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.005 | 153.8 | -2.70 | -17.3 | 19.9 | 0.29 | 69.0 | 49.1 | 12.7 | 33.0 | 1.50 | – |
| Butterworth command reducer only | 0.890 | 0.5 | -2.25 | -8.7 | 13.1 | 0.28 | 47.4 | 34.3 | 13.7 | 15.5 | 1.94 | – |
| learned: command history only | 0.712 | 0.1 | -1.77 | -8.7 | 1.2 | 0.50 | 3.8 | 2.6 | 0.0 | 0.2 | 1.28 | – |
| learned: decoder probs only | 0.791 | 0.3 | -1.95 | -8.8 | 16.6 | 0.53 | 31.1 | 14.5 | 5.4 | 6.3 | 1.84 | – |
| learned: probs + command (deployed) | 0.824 | 0.4 | -1.95 | -8.7 | 16.3 | 0.51 | 32.0 | 15.7 | 10.7 | 7.8 | 1.34 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S016.png)
