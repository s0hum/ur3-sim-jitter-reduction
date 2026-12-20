# Sim-in-the-loop jitter mitigation - S046

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.178; probsonly bal. acc 0.181; cmdonly bal. acc 0.226
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.959 | 140.9 | -3.28 | -17.7 | 18.2 | 0.37 | 53.7 | 35.5 | 14.5 | 27.0 | 0.32 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.897 | 30.8 | -2.27 | -12.8 | 16.8 | 0.38 | 46.3 | 29.5 | 9.8 | 9.3 | 1.16 | 0.0 |
| learned mitigator (this phase) | 0.785 | 20.5 | -2.46 | -13.8 | 3.7 | 0.40 | 12.4 | 8.7 | 15.4 | 9.3 | 2.37 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S046.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.962 | 186.9 | -3.32 | -18.2 | 18.2 | 0.37 | 53.7 | 35.5 | 14.5 | 27.0 | 0.32 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.897 | 40.9 | -2.27 | -13.0 | 16.9 | 0.38 | 46.5 | 29.6 | 9.8 | 9.3 | 1.15 | – |
| learned mitigator (this phase) | 0.785 | 26.7 | -2.49 | -13.9 | 3.7 | 0.40 | 12.4 | 8.7 | 15.4 | 9.3 | 2.37 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.960 | 151.6 | -3.29 | -17.7 | 18.2 | 0.37 | 53.7 | 35.5 | 14.5 | 27.0 | 0.32 | – |
| Butterworth command reducer only | 0.896 | 2.0 | -2.70 | -11.3 | 16.6 | 0.39 | 47.2 | 30.6 | 22.4 | 16.2 | 0.34 | – |
| learned: command history only | 1.095 | 10.8 | -2.80 | -14.7 | 25.2 | 0.30 | 85.8 | 60.6 | 31.7 | 42.2 | 0.49 | – |
| learned: decoder probs only | 0.714 | 1.6 | -1.58 | -inf | 0.0 | 0.00 | 1.4 | 1.4 | 2.8 | 0.0 | – | – |
| learned: probs + command (deployed) | 0.792 | 5.0 | -1.90 | -13.0 | 1.9 | 0.44 | 16.7 | 14.7 | 12.1 | 6.7 | 2.04 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S046.png)
