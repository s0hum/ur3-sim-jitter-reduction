# Sim-in-the-loop jitter mitigation - S109

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.469; probsonly bal. acc 0.487; cmdonly bal. acc 0.380
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.911 | 145.4 | -2.84 | -17.5 | 42.9 | 0.60 | 70.5 | 27.6 | 13.7 | 32.5 | 0.62 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.902 | 24.7 | -2.56 | -11.8 | 32.0 | 0.58 | 55.9 | 23.9 | 9.3 | 12.6 | 1.16 | 0.0 |
| learned mitigator (this phase) | 0.713 | 16.4 | -2.05 | -9.1 | 29.8 | 0.73 | 38.5 | 8.7 | 4.4 | 5.6 | 1.51 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S109.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.914 | 192.8 | -2.90 | -18.0 | 42.9 | 0.60 | 70.5 | 27.6 | 13.7 | 32.5 | 0.62 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.902 | 32.7 | -2.57 | -11.9 | 32.2 | 0.58 | 56.1 | 24.0 | 9.3 | 12.6 | 1.16 | – |
| learned mitigator (this phase) | 0.713 | 21.8 | -2.05 | -9.3 | 29.8 | 0.73 | 38.5 | 8.7 | 4.4 | 5.6 | 1.50 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.912 | 156.4 | -2.83 | -17.5 | 42.9 | 0.60 | 70.5 | 27.6 | 13.7 | 32.5 | 0.62 | – |
| Butterworth command reducer only | 0.849 | 2.0 | -2.52 | -11.1 | 37.6 | 0.61 | 61.3 | 23.7 | 17.6 | 18.9 | 0.86 | – |
| learned: command history only | 0.692 | 0.1 | -1.87 | -6.1 | 11.0 | 0.89 | 12.4 | 1.4 | 0.0 | 0.0 | 2.12 | – |
| learned: decoder probs only | 0.716 | 0.1 | -2.01 | -6.1 | 30.1 | 0.68 | 39.2 | 9.1 | 2.0 | 4.1 | 2.21 | – |
| learned: probs + command (deployed) | 0.704 | 0.2 | -2.05 | -6.8 | 37.5 | 0.80 | 45.6 | 8.1 | 5.4 | 5.3 | 1.52 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S109.png)
