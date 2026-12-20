# Sim-in-the-loop jitter mitigation - S060

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.194; probsonly bal. acc 0.183; cmdonly bal. acc 0.250
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.889 | 112.2 | -3.24 | -17.6 | 25.7 | 0.44 | 56.7 | 31.0 | 11.2 | 18.4 | 1.12 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.851 | 20.7 | -2.39 | -11.0 | 22.2 | 0.44 | 45.3 | 23.1 | 9.3 | 9.0 | 1.81 | 0.0 |
| learned mitigator (this phase) | 0.752 | 5.2 | -2.41 | -12.8 | 14.7 | 0.41 | 26.2 | 11.4 | 4.4 | 7.0 | 2.15 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S060.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.891 | 148.8 | -3.28 | -18.1 | 25.7 | 0.44 | 56.7 | 31.0 | 11.2 | 18.4 | 1.12 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.851 | 27.4 | -2.40 | -11.1 | 22.3 | 0.44 | 45.5 | 23.2 | 9.3 | 9.0 | 1.79 | – |
| learned mitigator (this phase) | 0.752 | 5.4 | -2.41 | -12.8 | 14.7 | 0.41 | 26.2 | 11.4 | 4.4 | 7.0 | 2.15 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.890 | 120.7 | -3.25 | -17.6 | 25.7 | 0.44 | 56.7 | 31.0 | 11.2 | 18.4 | 1.12 | – |
| Butterworth command reducer only | 0.859 | 2.7 | -2.61 | -10.5 | 24.4 | 0.45 | 53.0 | 28.7 | 16.6 | 17.2 | 1.16 | – |
| learned: command history only | 1.066 | 9.1 | -2.66 | -8.8 | 29.9 | 0.34 | 87.9 | 57.9 | 24.4 | 32.2 | 1.09 | – |
| learned: decoder probs only | 0.721 | 3.4 | -2.11 | -inf | 9.8 | 0.44 | 13.2 | 3.4 | 5.4 | 2.4 | 0.99 | – |
| learned: probs + command (deployed) | 0.778 | 5.5 | -2.75 | -13.0 | 12.8 | 0.36 | 27.9 | 15.1 | 4.9 | 6.8 | 1.76 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S060.png)
