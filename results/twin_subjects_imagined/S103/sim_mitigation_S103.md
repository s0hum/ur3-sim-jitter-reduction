# Sim-in-the-loop jitter mitigation - S103

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.216; probsonly bal. acc 0.211; cmdonly bal. acc 0.243
- output: soft, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.855 | 65.5 | -2.48 | -17.5 | 0.8 | 0.05 | 28.8 | 28.0 | 2.3 | 9.1 | 1.50 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.781 | 16.4 | -1.81 | -10.6 | 0.0 | 0.00 | 13.2 | 13.2 | 2.3 | 1.9 | – | 0.0 |
| learned mitigator (this phase) | 0.721 | 10.9 | -2.12 | -7.1 | 3.3 | 0.50 | 7.1 | 3.9 | 2.8 | 0.7 | 0.00 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S103.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.855 | 86.9 | -2.50 | -17.9 | 0.8 | 0.05 | 28.8 | 28.0 | 2.3 | 9.1 | 1.50 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.781 | 21.7 | -1.81 | -10.8 | 0.0 | 0.00 | 13.2 | 13.2 | 2.3 | 1.9 | – | – |
| learned mitigator (this phase) | 0.721 | 14.5 | -2.12 | -7.1 | 3.3 | 0.50 | 7.1 | 3.9 | 2.8 | 0.7 | 0.00 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.855 | 70.5 | -2.48 | -17.5 | 0.8 | 0.05 | 28.8 | 28.0 | 2.3 | 9.1 | 1.50 | – |
| Butterworth command reducer only | 0.807 | 0.2 | -1.93 | -8.8 | 0.8 | 0.02 | 20.6 | 19.8 | 5.1 | 5.2 | 0.00 | – |
| learned: command history only | 0.723 | 0.1 | -2.33 | 18.3 | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.918 | 0.1 | -2.32 | -4.7 | 23.9 | 0.27 | 72.1 | 48.2 | 5.1 | 1.2 | 0.00 | – |
| learned: probs + command (deployed) | 0.896 | 0.2 | -2.22 | -5.2 | 21.9 | 0.30 | 64.0 | 42.1 | 6.1 | 1.0 | 0.00 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S103.png)
