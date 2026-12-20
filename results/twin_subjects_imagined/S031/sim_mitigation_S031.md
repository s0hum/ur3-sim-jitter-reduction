# Sim-in-the-loop jitter mitigation - S031

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.408; probsonly bal. acc 0.416; cmdonly bal. acc 0.457
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.910 | 119.9 | -3.02 | -17.5 | 20.8 | 0.38 | 55.5 | 34.7 | 10.7 | 22.5 | 1.87 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.860 | 18.6 | -2.12 | -11.4 | 13.7 | 0.34 | 41.9 | 28.2 | 9.3 | 11.6 | 2.22 | 0.0 |
| learned mitigator (this phase) | 0.808 | 18.6 | -2.21 | -10.1 | 11.1 | 0.38 | 28.9 | 17.7 | 8.3 | 5.3 | 1.92 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S031.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.912 | 159.0 | -3.13 | -18.1 | 20.8 | 0.38 | 55.5 | 34.7 | 10.7 | 22.5 | 1.87 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.860 | 24.7 | -2.12 | -11.5 | 13.8 | 0.34 | 42.2 | 28.3 | 8.8 | 11.6 | 2.20 | – |
| learned mitigator (this phase) | 0.808 | 24.6 | -2.21 | -10.3 | 11.1 | 0.38 | 28.9 | 17.7 | 8.3 | 5.3 | 1.92 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.911 | 129.0 | -3.02 | -17.5 | 20.8 | 0.38 | 55.5 | 34.7 | 10.7 | 22.5 | 1.87 | – |
| Butterworth command reducer only | 0.875 | 1.7 | -2.35 | -10.6 | 17.8 | 0.36 | 49.8 | 31.9 | 10.7 | 14.5 | 1.95 | – |
| learned: command history only | 0.871 | 0.3 | -1.98 | -7.8 | 13.9 | 0.35 | 40.2 | 26.3 | 7.3 | 7.3 | 2.12 | – |
| learned: decoder probs only | 0.835 | 0.3 | -2.17 | -8.1 | 12.8 | 0.37 | 34.9 | 22.1 | 7.8 | 5.8 | 1.28 | – |
| learned: probs + command (deployed) | 0.843 | 0.3 | -2.19 | -8.2 | 14.2 | 0.37 | 38.0 | 23.8 | 8.8 | 6.1 | 1.56 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S031.png)
