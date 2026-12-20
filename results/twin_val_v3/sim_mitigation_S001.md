# Sim-in-the-loop jitter mitigation - S001

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged gazebo sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 0.994)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.405; probsonly bal. acc 0.396; cmdonly bal. acc 0.305
- output: hard, threshold 0.5, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.845 | 101.9 | -2.46 | -17.1 | 16.7 | 0.41 | 40.8 | 24.1 | 12.1 | 16.2 | 2.37 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.807 | 21.2 | -2.72 | -11.4 | 14.8 | 0.42 | 35.1 | 20.3 | 8.9 | 9.5 | 2.65 | 0.0 |
| learned mitigator (this phase) | 0.758 | 19.5 | -1.98 | -9.9 | 17.3 | 0.53 | 34.8 | 17.5 | 9.3 | 8.6 | 1.47 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S001.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.847 | 135.1 | -2.67 | -17.8 | 16.7 | 0.41 | 40.8 | 24.1 | 12.1 | 16.2 | 2.37 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.807 | 28.1 | -2.72 | -11.6 | 15.0 | 0.42 | 35.4 | 20.4 | 8.9 | 9.5 | 2.63 | – |
| learned mitigator (this phase) | 0.758 | 25.8 | -1.98 | -10.1 | 17.3 | 0.53 | 34.8 | 17.5 | 9.3 | 8.6 | 1.47 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.845 | 109.6 | -2.45 | -17.2 | 16.7 | 0.41 | 40.8 | 24.1 | 12.1 | 16.2 | 2.37 | – |
| Butterworth command reducer only | 0.815 | 1.4 | -2.26 | -10.0 | 14.5 | 0.39 | 36.7 | 22.2 | 10.7 | 10.7 | 2.58 | – |
| learned: command history only | 0.719 | 0.4 | -1.78 | -9.0 | 3.6 | 0.50 | 8.7 | 5.0 | 3.7 | 1.4 | 2.33 | – |
| learned: decoder probs only | 0.775 | 0.6 | -2.12 | -8.9 | 21.0 | 0.47 | 39.2 | 18.1 | 9.3 | 5.7 | 1.79 | – |
| learned: probs + command (deployed) | 0.788 | 0.6 | -2.11 | -9.2 | 19.4 | 0.46 | 40.7 | 21.3 | 10.3 | 8.3 | 1.99 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S001.png)
