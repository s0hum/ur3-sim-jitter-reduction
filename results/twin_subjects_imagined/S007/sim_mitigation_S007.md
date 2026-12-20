# Sim-in-the-loop jitter mitigation - S007

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.550; probsonly bal. acc 0.567; cmdonly bal. acc 0.498
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.825 | 103.2 | -2.53 | -17.0 | 48.0 | 0.71 | 67.5 | 19.6 | 10.7 | 20.5 | 1.37 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.765 | 21.8 | -2.68 | -11.2 | 43.0 | 0.76 | 56.4 | 13.4 | 14.9 | 12.9 | 1.71 | 0.0 |
| learned mitigator (this phase) | 0.696 | 15.9 | -2.25 | -8.4 | 42.0 | 0.79 | 53.5 | 11.5 | 5.1 | 7.4 | 1.35 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S007.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.826 | 136.8 | -2.56 | -18.0 | 48.0 | 0.71 | 67.5 | 19.6 | 10.7 | 20.5 | 1.37 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.765 | 28.9 | -2.67 | -11.4 | 43.2 | 0.77 | 56.6 | 13.4 | 14.5 | 12.9 | 1.69 | – |
| learned mitigator (this phase) | 0.696 | 21.1 | -2.26 | -8.5 | 42.0 | 0.79 | 53.5 | 11.5 | 5.1 | 7.4 | 1.35 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.825 | 111.0 | -2.54 | -17.1 | 48.0 | 0.71 | 67.5 | 19.6 | 10.7 | 20.5 | 1.37 | – |
| Butterworth command reducer only | 0.799 | 1.4 | -2.57 | -9.6 | 44.4 | 0.70 | 63.1 | 18.8 | 11.7 | 15.5 | 1.64 | – |
| learned: command history only | 0.721 | 0.2 | -2.37 | -6.3 | 28.1 | 0.67 | 41.9 | 13.8 | 7.9 | 9.5 | 2.27 | – |
| learned: decoder probs only | 0.705 | 0.2 | -2.15 | -6.3 | 47.5 | 0.75 | 62.4 | 14.8 | 4.7 | 6.9 | 1.37 | – |
| learned: probs + command (deployed) | 0.720 | 0.2 | -2.16 | -6.5 | 46.3 | 0.76 | 60.6 | 14.3 | 7.0 | 8.1 | 1.11 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S007.png)
