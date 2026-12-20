# Sim-in-the-loop jitter mitigation - S077

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.226; probsonly bal. acc 0.247; cmdonly bal. acc 0.302
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.845 | 122.3 | -2.88 | -17.4 | 29.3 | 0.48 | 55.5 | 26.2 | 9.3 | 23.0 | 1.06 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.823 | 31.8 | -2.18 | -13.1 | 24.1 | 0.48 | 46.5 | 22.4 | 10.2 | 11.2 | 1.40 | 0.0 |
| learned mitigator (this phase) | 0.831 | 35.1 | -2.77 | -15.0 | 29.7 | 0.43 | 63.0 | 33.4 | 16.6 | 19.4 | 1.66 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S077.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.847 | 162.1 | -2.91 | -17.9 | 29.3 | 0.48 | 55.5 | 26.2 | 9.3 | 23.0 | 1.06 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.823 | 42.1 | -2.18 | -13.4 | 24.3 | 0.48 | 46.8 | 22.5 | 10.2 | 11.2 | 1.38 | – |
| learned mitigator (this phase) | 0.831 | 46.1 | -2.77 | -15.3 | 29.8 | 0.43 | 63.1 | 33.3 | 16.6 | 19.4 | 1.65 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.845 | 131.6 | -2.87 | -17.5 | 29.3 | 0.48 | 55.5 | 26.2 | 9.3 | 23.0 | 1.06 | – |
| Butterworth command reducer only | 0.805 | 1.7 | -2.24 | -10.6 | 24.4 | 0.49 | 45.9 | 21.5 | 9.8 | 12.8 | 1.57 | – |
| learned: command history only | 1.019 | 9.7 | -2.87 | -13.9 | 31.7 | 0.39 | 78.3 | 46.7 | 21.5 | 31.5 | 0.64 | – |
| learned: decoder probs only | 1.000 | 8.7 | -2.52 | -13.4 | 27.7 | 0.32 | 86.7 | 59.0 | 17.1 | 18.9 | 1.65 | – |
| learned: probs + command (deployed) | 0.970 | 8.8 | -2.71 | -12.8 | 31.6 | 0.37 | 84.5 | 53.0 | 23.4 | 21.3 | 1.62 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S077.png)
