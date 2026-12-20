# Sim-in-the-loop jitter mitigation - S069

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.356; probsonly bal. acc 0.388; cmdonly bal. acc 0.306
- output: hard, threshold 0.5, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.852 | 106.8 | -2.60 | -17.6 | 18.5 | 0.43 | 42.0 | 23.5 | 4.4 | 17.7 | 1.94 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.836 | 23.3 | -2.31 | -13.0 | 14.9 | 0.44 | 34.7 | 19.8 | 6.3 | 13.1 | 2.42 | 0.0 |
| learned mitigator (this phase) | 0.779 | 10.0 | -1.75 | -10.6 | 3.2 | 0.25 | 22.1 | 18.9 | 2.0 | 3.9 | 2.50 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S069.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.854 | 141.6 | -2.66 | -18.0 | 18.5 | 0.43 | 42.0 | 23.5 | 4.4 | 17.7 | 1.94 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.836 | 30.8 | -2.31 | -13.2 | 15.0 | 0.44 | 35.1 | 20.1 | 6.3 | 13.1 | 2.40 | – |
| learned mitigator (this phase) | 0.779 | 13.3 | -1.75 | -10.7 | 3.2 | 0.25 | 22.1 | 18.9 | 2.0 | 3.9 | 2.50 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.853 | 114.9 | -2.60 | -17.6 | 18.5 | 0.43 | 42.0 | 23.5 | 4.4 | 17.7 | 1.94 | – |
| Butterworth command reducer only | 0.837 | 2.6 | -2.31 | -11.5 | 14.7 | 0.43 | 35.1 | 20.4 | 6.8 | 13.6 | 2.38 | – |
| learned: command history only | 0.713 | 0.3 | -1.64 | -9.5 | 0.4 | 0.50 | 1.1 | 0.7 | 1.0 | 0.5 | 3.42 | – |
| learned: decoder probs only | 0.790 | 0.4 | -1.96 | -9.3 | 2.7 | 0.35 | 27.2 | 24.5 | 0.5 | 1.9 | 1.48 | – |
| learned: probs + command (deployed) | 0.789 | 0.5 | -1.85 | -9.4 | 2.6 | 0.42 | 25.4 | 22.8 | 2.4 | 3.4 | 1.79 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S069.png)
