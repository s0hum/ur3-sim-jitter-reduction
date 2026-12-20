# Sim-in-the-loop jitter mitigation - S008

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.392; probsonly bal. acc 0.399; cmdonly bal. acc 0.352
- output: hard, threshold 0.5, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.773 | 96.3 | -2.57 | -17.5 | 24.6 | 0.55 | 39.3 | 14.8 | 4.4 | 13.1 | 2.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.747 | 13.8 | -1.99 | -9.9 | 20.4 | 0.52 | 31.5 | 11.1 | 4.9 | 9.0 | 2.59 | 0.0 |
| learned mitigator (this phase) | 0.729 | 13.2 | -1.80 | -10.5 | 15.8 | 0.54 | 19.9 | 4.1 | 3.4 | 3.4 | 3.06 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S008.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.775 | 127.7 | -2.66 | -18.0 | 24.6 | 0.55 | 39.3 | 14.8 | 4.4 | 13.1 | 2.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.747 | 18.3 | -1.99 | -9.9 | 20.6 | 0.53 | 31.8 | 11.2 | 3.9 | 9.0 | 2.57 | – |
| learned mitigator (this phase) | 0.729 | 17.4 | -1.81 | -10.7 | 15.8 | 0.54 | 19.9 | 4.1 | 3.4 | 3.4 | 3.06 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.773 | 103.6 | -2.57 | -17.6 | 24.6 | 0.55 | 39.4 | 14.8 | 4.4 | 13.1 | 2.00 | – |
| Butterworth command reducer only | 0.747 | 1.3 | -1.99 | -9.9 | 20.6 | 0.53 | 31.8 | 11.2 | 4.4 | 9.2 | 2.57 | – |
| learned: command history only | 0.709 | 0.4 | -1.85 | -9.6 | 12.6 | 0.48 | 13.4 | 0.8 | 2.0 | 2.4 | 2.64 | – |
| learned: decoder probs only | 0.791 | 0.6 | -1.96 | -8.8 | 20.0 | 0.43 | 39.4 | 19.4 | 3.4 | 4.8 | 1.10 | – |
| learned: probs + command (deployed) | 0.740 | 0.5 | -1.78 | -9.0 | 16.0 | 0.44 | 24.9 | 8.9 | 2.9 | 3.4 | 3.29 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S008.png)
