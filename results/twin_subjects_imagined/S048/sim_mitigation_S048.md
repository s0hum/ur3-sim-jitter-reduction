# Sim-in-the-loop jitter mitigation - S048

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.275; probsonly bal. acc 0.316; cmdonly bal. acc 0.276
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.773 | 76.6 | -2.54 | -17.0 | 23.2 | 0.43 | 30.4 | 7.1 | 6.8 | 8.0 | 0.76 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.768 | 27.3 | -2.11 | -13.2 | 21.5 | 0.42 | 28.8 | 7.2 | 9.3 | 6.5 | 2.00 | 0.0 |
| learned mitigator (this phase) | 0.825 | 29.3 | -2.64 | -inf | 25.0 | 0.40 | 36.7 | 11.7 | 18.5 | 13.3 | 0.62 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S048.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.774 | 101.5 | -2.85 | -17.6 | 23.2 | 0.43 | 30.4 | 7.1 | 6.8 | 8.0 | 0.76 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.768 | 36.1 | -2.12 | -13.4 | 21.7 | 0.42 | 28.9 | 7.3 | 9.3 | 6.5 | 2.00 | – |
| learned mitigator (this phase) | 0.825 | 38.5 | -2.78 | -inf | 25.0 | 0.40 | 36.8 | 11.7 | 18.5 | 13.3 | 0.62 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.773 | 82.4 | -2.54 | -17.1 | 23.3 | 0.43 | 30.4 | 7.1 | 6.8 | 8.0 | 0.76 | – |
| Butterworth command reducer only | 0.764 | 1.8 | -2.10 | -11.1 | 21.8 | 0.43 | 29.0 | 7.2 | 11.7 | 6.5 | 1.10 | – |
| learned: command history only | 1.098 | 5.8 | -2.54 | -12.1 | 43.4 | 0.48 | 89.9 | 46.5 | 9.8 | 14.3 | 0.48 | – |
| learned: decoder probs only | 1.081 | 5.5 | -2.50 | -3.7 | 35.7 | 0.38 | 96.6 | 60.9 | 13.7 | 9.9 | 0.00 | – |
| learned: probs + command (deployed) | 1.055 | 6.2 | -2.48 | 0.4 | 37.4 | 0.39 | 96.3 | 58.9 | 16.1 | 10.7 | 0.31 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S048.png)
