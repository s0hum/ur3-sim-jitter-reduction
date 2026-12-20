# Sim-in-the-loop jitter mitigation - S019

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.635; probsonly bal. acc 0.634; cmdonly bal. acc 0.545
- output: soft, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.773 | 115.5 | -2.98 | -17.4 | 48.1 | 0.67 | 71.6 | 23.5 | 11.2 | 23.8 | 1.25 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.754 | 21.7 | -2.17 | -11.1 | 37.0 | 0.66 | 55.1 | 18.2 | 9.8 | 13.6 | 1.84 | 0.0 |
| learned mitigator (this phase) | 0.580 | 4.7 | -1.98 | -5.7 | 49.2 | 0.91 | 52.9 | 3.8 | 5.9 | 7.5 | 1.23 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S019.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.775 | 153.1 | -2.99 | -18.0 | 48.1 | 0.67 | 71.6 | 23.5 | 11.2 | 23.8 | 1.25 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.754 | 28.7 | -2.17 | -11.2 | 37.2 | 0.66 | 55.6 | 18.4 | 9.3 | 13.6 | 1.82 | – |
| learned mitigator (this phase) | 0.580 | 6.2 | -1.98 | -5.7 | 49.3 | 0.91 | 53.0 | 3.7 | 5.9 | 7.5 | 1.21 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.774 | 124.2 | -2.97 | -17.4 | 48.1 | 0.67 | 71.6 | 23.5 | 11.2 | 23.8 | 1.25 | – |
| Butterworth command reducer only | 0.743 | 1.6 | -2.30 | -9.9 | 43.9 | 0.68 | 64.2 | 20.2 | 10.7 | 17.9 | 1.63 | – |
| learned: command history only | 0.682 | 0.2 | -1.92 | -6.3 | 20.7 | 0.79 | 26.3 | 5.6 | 3.4 | 6.1 | 2.27 | – |
| learned: decoder probs only | 0.578 | 0.1 | -1.90 | -5.1 | 53.8 | 0.91 | 58.2 | 4.4 | 4.4 | 6.5 | 1.22 | – |
| learned: probs + command (deployed) | 0.581 | 0.2 | -1.95 | -5.4 | 48.4 | 0.92 | 51.7 | 3.3 | 6.3 | 6.5 | 1.16 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S019.png)
