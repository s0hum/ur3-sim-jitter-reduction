# Sim-in-the-loop jitter mitigation - S053

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.175; probsonly bal. acc 0.182; cmdonly bal. acc 0.188
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.053 | 139.4 | -3.03 | -17.3 | 11.6 | 0.18 | 66.7 | 55.1 | 8.3 | 30.5 | 1.56 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 1.002 | 27.3 | -2.27 | -12.3 | 8.1 | 0.15 | 56.0 | 47.9 | 10.7 | 12.4 | 1.45 | 0.0 |
| learned mitigator (this phase) | 0.775 | 10.6 | -1.66 | -13.3 | 0.5 | 0.06 | 9.9 | 9.4 | 2.9 | 0.5 | 1.34 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S053.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.056 | 184.8 | -3.09 | -18.2 | 11.6 | 0.18 | 66.7 | 55.1 | 8.3 | 30.5 | 1.56 | – |
| Butterworth reducer + decision filter (Phase 5) | 1.002 | 36.1 | -2.27 | -12.6 | 8.1 | 0.15 | 56.0 | 47.9 | 10.7 | 12.4 | 1.45 | – |
| learned mitigator (this phase) | 0.775 | 14.0 | -1.67 | -13.4 | 0.5 | 0.06 | 9.9 | 9.4 | 2.9 | 0.5 | 1.34 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.054 | 149.9 | -3.02 | -17.2 | 11.6 | 0.18 | 66.7 | 55.1 | 8.3 | 30.5 | 1.56 | – |
| Butterworth command reducer only | 0.997 | 1.1 | -2.40 | -10.3 | 9.5 | 0.16 | 59.8 | 50.3 | 16.1 | 17.0 | 1.98 | – |
| learned: command history only | 0.709 | 0.0 | – | – | 0.0 | – | 0.0 | 0.0 | 0.0 | 0.0 | – | – |
| learned: decoder probs only | 0.743 | 2.6 | -1.56 | -12.3 | 0.2 | 0.18 | 5.3 | 5.1 | 2.9 | 1.0 | 1.38 | – |
| learned: probs + command (deployed) | 0.796 | 3.7 | -2.20 | -12.5 | 0.5 | 0.13 | 14.1 | 13.6 | 6.8 | 2.2 | 1.34 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S053.png)
