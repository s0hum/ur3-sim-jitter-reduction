# Sim-in-the-loop jitter mitigation - S059

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.319; probsonly bal. acc 0.304; cmdonly bal. acc 0.258
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.958 | 131.5 | -3.34 | -17.7 | 15.5 | 0.31 | 50.4 | 34.9 | 9.8 | 21.6 | 1.50 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.910 | 16.4 | -2.15 | -11.6 | 11.4 | 0.31 | 37.0 | 25.6 | 9.8 | 11.6 | 1.04 | 0.0 |
| learned mitigator (this phase) | 0.882 | 14.1 | -1.93 | -10.4 | 3.9 | 0.12 | 31.9 | 28.0 | 7.3 | 5.6 | 1.93 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S059.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.961 | 174.3 | -3.35 | -17.9 | 15.5 | 0.31 | 50.4 | 34.9 | 9.8 | 21.6 | 1.50 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.910 | 21.7 | -2.16 | -11.6 | 11.6 | 0.31 | 37.4 | 25.9 | 8.8 | 11.6 | 1.03 | – |
| learned mitigator (this phase) | 0.882 | 18.7 | -1.94 | -10.6 | 3.9 | 0.12 | 31.9 | 28.0 | 7.3 | 5.6 | 1.93 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.959 | 141.4 | -3.34 | -17.6 | 15.5 | 0.31 | 50.4 | 34.9 | 9.8 | 21.6 | 1.50 | – |
| Butterworth command reducer only | 0.907 | 1.8 | -2.18 | -11.3 | 11.6 | 0.30 | 38.0 | 26.4 | 12.2 | 13.6 | 1.33 | – |
| learned: command history only | 0.711 | 0.1 | -3.84 | -9.0 | 0.0 | – | 0.0 | 0.0 | 0.5 | 0.0 | – | – |
| learned: decoder probs only | 0.788 | 0.2 | -1.67 | -7.8 | 7.9 | 0.33 | 25.0 | 17.1 | 2.9 | 1.9 | 0.95 | – |
| learned: probs + command (deployed) | 0.898 | 0.4 | -1.90 | -9.1 | 6.2 | 0.15 | 38.1 | 31.9 | 7.3 | 5.8 | 1.41 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S059.png)
