# Sim-in-the-loop jitter mitigation - S065

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.176; probsonly bal. acc 0.188; cmdonly bal. acc 0.219
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.892 | 125.4 | -2.78 | -17.7 | 14.6 | 0.32 | 48.9 | 34.3 | 9.3 | 22.0 | 1.69 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.866 | 20.8 | -2.21 | -12.8 | 9.6 | 0.31 | 35.6 | 26.1 | 10.7 | 11.9 | 3.25 | 0.0 |
| learned mitigator (this phase) | 0.823 | 7.1 | -2.34 | -13.5 | 8.1 | 0.33 | 27.7 | 19.6 | 12.1 | 16.5 | 1.78 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S065.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.894 | 166.3 | -2.86 | -18.0 | 14.6 | 0.32 | 48.9 | 34.3 | 9.3 | 22.0 | 1.69 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.866 | 27.5 | -2.23 | -13.0 | 9.7 | 0.31 | 36.0 | 26.2 | 10.7 | 11.9 | 3.24 | – |
| learned mitigator (this phase) | 0.823 | 7.3 | -2.35 | -13.6 | 8.1 | 0.32 | 27.7 | 19.6 | 12.1 | 16.5 | 1.78 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.892 | 134.9 | -2.78 | -17.7 | 14.6 | 0.32 | 48.9 | 34.3 | 9.3 | 21.9 | 1.69 | – |
| Butterworth command reducer only | 0.855 | 3.0 | -2.15 | -12.3 | 11.2 | 0.33 | 37.4 | 26.2 | 14.5 | 15.3 | 2.11 | – |
| learned: command history only | 1.083 | 8.4 | -2.60 | -11.9 | 26.1 | 0.30 | 87.7 | 61.5 | 19.6 | 28.9 | 0.77 | – |
| learned: decoder probs only | 0.777 | 5.7 | -2.11 | -13.1 | 8.6 | 0.42 | 22.3 | 13.7 | 8.4 | 10.7 | 2.12 | – |
| learned: probs + command (deployed) | 0.793 | 6.7 | -2.33 | -13.5 | 9.8 | 0.40 | 24.8 | 15.0 | 10.7 | 13.1 | 1.78 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S065.png)
