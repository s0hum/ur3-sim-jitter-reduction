# Sim-in-the-loop jitter mitigation - S108

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.332; probsonly bal. acc 0.323; cmdonly bal. acc 0.368
- output: hard, threshold 0.4, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.929 | 117.7 | -2.85 | -15.5 | 20.7 | 0.37 | 53.7 | 33.0 | 10.2 | 21.1 | 1.75 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.847 | 24.2 | -2.10 | -11.4 | 16.2 | 0.35 | 36.5 | 20.2 | 5.4 | 7.0 | 2.89 | 0.0 |
| learned mitigator (this phase) | 0.828 | 23.2 | -2.13 | -11.7 | 13.8 | 0.36 | 32.0 | 18.3 | 6.8 | 7.0 | 2.23 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S108.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.931 | 156.1 | -2.91 | -18.0 | 20.7 | 0.37 | 53.7 | 33.0 | 10.2 | 21.1 | 1.75 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.847 | 32.1 | -2.11 | -11.6 | 16.2 | 0.35 | 36.5 | 20.3 | 4.9 | 7.0 | 2.89 | – |
| learned mitigator (this phase) | 0.829 | 30.8 | -2.13 | -12.0 | 13.8 | 0.36 | 32.1 | 18.3 | 6.8 | 7.0 | 2.23 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.930 | 126.7 | -2.85 | -15.5 | 20.7 | 0.37 | 53.7 | 33.0 | 10.2 | 21.1 | 1.75 | – |
| Butterworth command reducer only | 0.840 | 0.4 | -2.03 | -9.1 | 18.4 | 0.37 | 43.0 | 24.6 | 10.2 | 8.7 | 1.62 | – |
| learned: command history only | 0.841 | 0.6 | -2.03 | -9.4 | 15.0 | 0.32 | 33.9 | 18.9 | 7.3 | 7.3 | 2.13 | – |
| learned: decoder probs only | 0.852 | 0.6 | -1.99 | -8.8 | 10.2 | 0.29 | 35.8 | 25.5 | 7.8 | 5.3 | 2.08 | – |
| learned: probs + command (deployed) | 0.885 | 0.7 | -2.14 | -9.8 | 17.4 | 0.33 | 46.1 | 28.7 | 9.8 | 7.3 | 1.97 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S108.png)
