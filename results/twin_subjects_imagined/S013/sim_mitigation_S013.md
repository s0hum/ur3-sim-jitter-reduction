# Sim-in-the-loop jitter mitigation - S013

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.407; probsonly bal. acc 0.410; cmdonly bal. acc 0.296
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.906 | 142.2 | -2.92 | -17.5 | 31.5 | 0.49 | 64.0 | 32.5 | 10.2 | 36.6 | 1.31 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.816 | 22.1 | -2.03 | -11.7 | 27.5 | 0.55 | 48.8 | 21.3 | 11.2 | 13.3 | 2.00 | 0.0 |
| learned mitigator (this phase) | 0.836 | 24.1 | -2.20 | -11.4 | 20.8 | 0.44 | 46.6 | 25.8 | 12.7 | 12.1 | 1.61 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S013.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.909 | 188.5 | -2.92 | -18.1 | 31.5 | 0.49 | 64.0 | 32.5 | 10.2 | 36.6 | 1.31 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.816 | 29.3 | -2.02 | -11.9 | 27.5 | 0.55 | 48.8 | 21.3 | 11.2 | 13.3 | 2.00 | – |
| learned mitigator (this phase) | 0.836 | 31.9 | -2.20 | -11.6 | 20.8 | 0.44 | 46.6 | 25.8 | 13.2 | 12.1 | 1.60 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.907 | 153.0 | -2.91 | -17.5 | 31.5 | 0.49 | 64.0 | 32.5 | 10.2 | 36.6 | 1.31 | – |
| Butterworth command reducer only | 0.809 | 1.2 | -2.22 | -9.9 | 29.6 | 0.53 | 55.3 | 25.7 | 17.1 | 22.8 | 1.34 | – |
| learned: command history only | 0.778 | 0.5 | -2.07 | -7.8 | 26.1 | 0.53 | 46.6 | 20.5 | 13.2 | 12.1 | 1.71 | – |
| learned: decoder probs only | 0.904 | 0.5 | -2.04 | -8.6 | 22.6 | 0.39 | 60.2 | 37.6 | 7.3 | 10.9 | 0.94 | – |
| learned: probs + command (deployed) | 0.850 | 0.5 | -2.13 | -8.3 | 30.1 | 0.52 | 57.4 | 27.4 | 13.2 | 11.6 | 2.16 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S013.png)
