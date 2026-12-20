# Sim-in-the-loop jitter mitigation - S043

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.487; probsonly bal. acc 0.494; cmdonly bal. acc 0.410
- output: hard, threshold 0.5, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.836 | 114.1 | -2.55 | -15.6 | 42.1 | 0.57 | 72.8 | 30.7 | 10.2 | 23.5 | 1.18 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.795 | 27.6 | -2.21 | -11.9 | 37.2 | 0.59 | 61.2 | 24.0 | 8.8 | 13.6 | 1.71 | 0.0 |
| learned mitigator (this phase) | 0.780 | 21.8 | -2.00 | -9.7 | 32.1 | 0.62 | 48.2 | 16.0 | 4.9 | 8.2 | 2.02 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S043.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.838 | 151.2 | -2.55 | -17.9 | 42.1 | 0.57 | 72.8 | 30.7 | 10.2 | 23.5 | 1.18 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.795 | 36.5 | -2.21 | -12.1 | 37.4 | 0.59 | 61.5 | 24.1 | 8.8 | 13.6 | 1.70 | – |
| learned mitigator (this phase) | 0.780 | 28.9 | -2.00 | -9.9 | 32.2 | 0.62 | 48.3 | 16.1 | 4.9 | 8.2 | 2.00 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.836 | 122.7 | -2.55 | -15.5 | 42.1 | 0.57 | 72.7 | 30.7 | 10.2 | 23.5 | 1.18 | – |
| Butterworth command reducer only | 0.801 | 1.6 | -2.17 | -10.4 | 39.3 | 0.58 | 67.1 | 27.8 | 9.8 | 17.2 | 1.56 | – |
| learned: command history only | 0.794 | 0.3 | -2.07 | -7.9 | 22.9 | 0.50 | 40.5 | 17.6 | 6.8 | 8.0 | 2.12 | – |
| learned: decoder probs only | 0.806 | 0.3 | -2.06 | -8.0 | 29.7 | 0.57 | 48.0 | 18.3 | 5.9 | 8.2 | 2.07 | – |
| learned: probs + command (deployed) | 0.797 | 0.3 | -2.03 | -8.1 | 33.0 | 0.56 | 55.0 | 22.0 | 6.8 | 8.5 | 1.96 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S043.png)
