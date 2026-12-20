# Sim-in-the-loop jitter mitigation - S055

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.243; probsonly bal. acc 0.231; cmdonly bal. acc 0.278
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.984 | 136.6 | -2.76 | -17.7 | 17.1 | 0.28 | 64.4 | 47.3 | 12.2 | 30.5 | 1.38 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.908 | 24.3 | -2.27 | -12.9 | 11.3 | 0.28 | 44.7 | 33.4 | 11.2 | 15.3 | 2.15 | 0.0 |
| learned mitigator (this phase) | 0.766 | 25.9 | -3.25 | -14.4 | 14.5 | 0.46 | 31.5 | 17.0 | 7.3 | 12.8 | 1.25 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S055.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.986 | 181.1 | -2.77 | -18.1 | 17.1 | 0.28 | 64.4 | 47.3 | 12.2 | 30.5 | 1.38 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.909 | 32.2 | -2.29 | -13.1 | 11.4 | 0.28 | 45.0 | 33.6 | 11.2 | 15.3 | 2.13 | – |
| learned mitigator (this phase) | 0.766 | 33.9 | -3.28 | -14.7 | 14.6 | 0.46 | 31.6 | 17.0 | 6.8 | 12.8 | 1.25 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.984 | 147.0 | -2.77 | -17.7 | 17.1 | 0.28 | 64.4 | 47.3 | 12.2 | 30.5 | 1.38 | – |
| Butterworth command reducer only | 0.922 | 1.9 | -2.27 | -11.3 | 13.5 | 0.28 | 52.1 | 38.6 | 12.2 | 19.1 | 1.60 | – |
| learned: command history only | 1.087 | 11.6 | -2.73 | -13.1 | 33.0 | 0.37 | 88.9 | 55.9 | 30.7 | 47.0 | 0.96 | – |
| learned: decoder probs only | 0.829 | 6.4 | -2.52 | -13.1 | 19.0 | 0.38 | 54.2 | 35.2 | 5.9 | 10.4 | 1.19 | – |
| learned: probs + command (deployed) | 0.822 | 6.9 | -2.73 | -13.1 | 24.9 | 0.44 | 57.8 | 32.9 | 6.8 | 13.8 | 1.07 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S055.png)
