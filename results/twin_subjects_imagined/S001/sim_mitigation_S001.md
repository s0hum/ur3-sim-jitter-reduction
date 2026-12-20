# Sim-in-the-loop jitter mitigation - S001

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.559; probsonly bal. acc 0.574; cmdonly bal. acc 0.520
- output: soft, low-pass 1.00 Hz (0.5 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.857 | 93.8 | -3.46 | -17.4 | 8.2 | 0.26 | 36.7 | 28.4 | 12.1 | 14.3 | 1.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.805 | 21.3 | -2.17 | -12.0 | 5.6 | 0.33 | 26.7 | 21.2 | 7.5 | 6.0 | 2.22 | 0.0 |
| learned mitigator (this phase) | 0.729 | 14.7 | -2.22 | -11.6 | 3.5 | 0.28 | 17.0 | 13.5 | 3.3 | 4.1 | 3.14 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S001.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.858 | 124.4 | -3.95 | -18.1 | 8.2 | 0.26 | 36.7 | 28.4 | 12.1 | 14.3 | 1.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.805 | 28.3 | -2.18 | -12.2 | 5.6 | 0.33 | 26.8 | 21.2 | 7.5 | 6.0 | 2.20 | – |
| learned mitigator (this phase) | 0.729 | 19.4 | -2.22 | -11.7 | 3.5 | 0.28 | 17.1 | 13.6 | 3.3 | 4.1 | 3.14 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.857 | 100.9 | -3.47 | -17.5 | 8.2 | 0.26 | 36.7 | 28.4 | 12.1 | 14.3 | 1.75 | – |
| Butterworth command reducer only | 0.825 | 1.3 | -2.25 | -10.5 | 7.1 | 0.27 | 34.7 | 27.5 | 9.8 | 10.5 | 2.32 | – |
| learned: command history only | 0.746 | 0.7 | -2.30 | -6.3 | 4.1 | 0.28 | 25.5 | 21.4 | 6.5 | 6.7 | 2.60 | – |
| learned: decoder probs only | 0.806 | 0.6 | -2.15 | -8.8 | 5.7 | 0.36 | 43.5 | 37.8 | 7.0 | 2.6 | 2.80 | – |
| learned: probs + command (deployed) | 0.784 | 0.7 | -2.19 | -9.1 | 3.7 | 0.28 | 39.6 | 35.9 | 7.9 | 4.1 | 3.06 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S001.png)
