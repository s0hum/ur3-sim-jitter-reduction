# Sim-in-the-loop jitter mitigation - S091

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.359; probsonly bal. acc 0.346; cmdonly bal. acc 0.302
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.999 | 132.8 | -2.78 | -17.5 | 15.8 | 0.25 | 51.1 | 35.3 | 4.4 | 24.2 | 1.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.890 | 31.7 | -2.22 | -12.7 | 14.8 | 0.32 | 32.9 | 18.1 | 10.2 | 9.9 | 0.40 | 0.0 |
| learned mitigator (this phase) | 0.988 | 35.8 | -3.30 | -14.2 | 16.1 | 0.29 | 59.2 | 43.1 | 15.6 | 14.5 | 0.06 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S091.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.001 | 176.0 | -2.84 | -17.9 | 15.8 | 0.25 | 51.1 | 35.3 | 4.4 | 24.2 | 1.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.890 | 42.0 | -2.22 | -12.9 | 14.8 | 0.32 | 32.8 | 18.1 | 10.2 | 9.9 | 0.40 | – |
| learned mitigator (this phase) | 0.988 | 47.4 | -3.32 | -14.5 | 16.1 | 0.29 | 59.3 | 43.2 | 15.6 | 14.5 | 0.06 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.999 | 142.9 | -2.77 | -17.4 | 15.8 | 0.25 | 51.1 | 35.3 | 4.4 | 24.2 | 1.00 | – |
| Butterworth command reducer only | 0.921 | 1.1 | -2.51 | -11.1 | 11.9 | 0.26 | 37.6 | 25.7 | 15.1 | 12.1 | 0.00 | – |
| learned: command history only | 0.843 | 0.4 | -1.98 | -9.2 | 15.7 | 0.34 | 35.3 | 19.6 | 11.7 | 8.0 | 0.10 | – |
| learned: decoder probs only | 1.034 | 0.5 | -2.30 | -7.9 | 28.0 | 0.34 | 85.3 | 57.3 | 12.2 | 7.8 | 0.00 | – |
| learned: probs + command (deployed) | 1.036 | 0.4 | -2.27 | -5.6 | 28.3 | 0.35 | 85.1 | 56.8 | 11.7 | 8.7 | 0.02 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S091.png)
