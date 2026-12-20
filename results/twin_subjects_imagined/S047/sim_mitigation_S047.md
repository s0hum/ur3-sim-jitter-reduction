# Sim-in-the-loop jitter mitigation - S047

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.179; probsonly bal. acc 0.185; cmdonly bal. acc 0.222
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.092 | 168.7 | -3.11 | -17.6 | 20.9 | 0.25 | 78.4 | 57.5 | 10.2 | 41.0 | 1.24 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 1.019 | 21.9 | -2.21 | -9.2 | 8.2 | 0.15 | 53.2 | 44.9 | 7.3 | 7.8 | 0.75 | 0.0 |
| learned mitigator (this phase) | 0.718 | 0.9 | -1.56 | -12.4 | 0.0 | 0.00 | 0.9 | 0.9 | 0.5 | 0.0 | – | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S047.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.096 | 223.6 | -3.22 | -18.2 | 20.9 | 0.25 | 78.4 | 57.5 | 10.2 | 41.0 | 1.24 | – |
| Butterworth reducer + decision filter (Phase 5) | 1.019 | 29.0 | -2.21 | -9.3 | 8.2 | 0.14 | 53.2 | 45.0 | 7.3 | 7.8 | 0.75 | – |
| learned mitigator (this phase) | 0.718 | 0.9 | -1.56 | -12.3 | 0.0 | 0.00 | 0.9 | 0.9 | 0.5 | 0.0 | – | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.093 | 181.4 | -3.10 | -17.4 | 20.9 | 0.25 | 78.3 | 57.5 | 10.2 | 41.0 | 1.24 | – |
| Butterworth command reducer only | 0.967 | 0.5 | -2.19 | -9.5 | 16.1 | 0.25 | 62.0 | 45.9 | 17.1 | 18.2 | 2.33 | – |
| learned: command history only | 1.085 | 11.1 | -2.55 | -13.9 | 20.7 | 0.27 | 77.8 | 57.1 | 23.4 | 47.8 | 0.80 | – |
| learned: decoder probs only | 0.709 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: probs + command (deployed) | 0.724 | 1.5 | -1.55 | -12.7 | 0.0 | 0.00 | 1.5 | 1.5 | 1.5 | 0.2 | – | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S047.png)
