# Sim-in-the-loop jitter mitigation - S062

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.379; probsonly bal. acc 0.380; cmdonly bal. acc 0.419
- output: hard, threshold 0.4, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.890 | 113.2 | -2.56 | -17.3 | 19.0 | 0.37 | 55.3 | 36.3 | 9.3 | 19.2 | 1.38 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.836 | 30.5 | -2.20 | -13.6 | 17.7 | 0.40 | 45.8 | 28.2 | 9.8 | 12.6 | 1.96 | 0.0 |
| learned mitigator (this phase) | 0.827 | 23.3 | -2.14 | -13.1 | 18.6 | 0.43 | 43.4 | 24.8 | 4.4 | 8.7 | 2.17 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S062.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.892 | 150.1 | -2.63 | -17.8 | 19.0 | 0.37 | 55.3 | 36.3 | 9.3 | 19.2 | 1.38 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.836 | 40.5 | -2.20 | -13.8 | 17.8 | 0.40 | 46.1 | 28.3 | 9.8 | 12.6 | 1.94 | – |
| learned mitigator (this phase) | 0.827 | 30.8 | -2.14 | -13.3 | 18.6 | 0.43 | 43.4 | 24.8 | 4.4 | 8.7 | 2.17 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.891 | 121.8 | -2.56 | -17.3 | 19.0 | 0.37 | 55.3 | 36.3 | 9.3 | 19.1 | 1.38 | – |
| Butterworth command reducer only | 0.849 | 1.6 | -2.09 | -11.2 | 17.1 | 0.37 | 48.9 | 31.8 | 10.7 | 15.8 | 1.89 | – |
| learned: command history only | 0.820 | 0.7 | -1.88 | -9.8 | 15.8 | 0.40 | 40.1 | 24.4 | 7.3 | 10.2 | 2.82 | – |
| learned: decoder probs only | 0.783 | 0.7 | -1.87 | -9.2 | 27.0 | 0.51 | 48.7 | 21.7 | 2.4 | 8.0 | 1.95 | – |
| learned: probs + command (deployed) | 0.909 | 0.7 | -2.18 | -9.3 | 25.8 | 0.42 | 56.1 | 30.3 | 4.9 | 9.9 | 2.23 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S062.png)
