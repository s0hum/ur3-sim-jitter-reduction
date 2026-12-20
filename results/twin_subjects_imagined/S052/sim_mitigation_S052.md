# Sim-in-the-loop jitter mitigation - S052

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.225; probsonly bal. acc 0.218; cmdonly bal. acc 0.207
- output: hard, threshold 0, low-pass 2.00 Hz (1 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.034 | 129.0 | -2.77 | -16.8 | 30.1 | 0.36 | 83.4 | 53.3 | 11.7 | 32.0 | 1.56 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.943 | 29.1 | -2.37 | -12.7 | 25.5 | 0.38 | 69.7 | 44.2 | 17.1 | 17.5 | 1.06 | 0.0 |
| learned mitigator (this phase) | 0.954 | 35.3 | -3.20 | -14.9 | 22.9 | 0.37 | 63.2 | 40.2 | 19.5 | 27.2 | 1.26 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S052.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.037 | 171.0 | -2.76 | -18.0 | 30.1 | 0.36 | 83.4 | 53.3 | 11.7 | 32.0 | 1.56 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.943 | 38.6 | -2.38 | -12.9 | 25.6 | 0.38 | 69.9 | 44.4 | 16.6 | 17.5 | 1.04 | – |
| learned mitigator (this phase) | 0.954 | 46.3 | -3.22 | -15.2 | 22.9 | 0.37 | 63.2 | 40.2 | 19.5 | 27.2 | 1.25 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.035 | 138.8 | -2.77 | -16.6 | 30.1 | 0.36 | 83.4 | 53.3 | 11.7 | 32.0 | 1.56 | – |
| Butterworth command reducer only | 0.979 | 1.8 | -2.40 | -10.7 | 28.8 | 0.37 | 78.8 | 50.0 | 15.6 | 26.2 | 0.85 | – |
| learned: command history only | 1.003 | 9.9 | -2.58 | -13.1 | 38.1 | 0.44 | 86.4 | 48.3 | 20.5 | 44.6 | 0.26 | – |
| learned: decoder probs only | 1.067 | 7.4 | -2.52 | -8.7 | 33.0 | 0.35 | 90.8 | 57.8 | 11.7 | 24.0 | 1.28 | – |
| learned: probs + command (deployed) | 1.019 | 9.0 | -2.55 | -13.3 | 39.4 | 0.43 | 91.8 | 52.5 | 15.6 | 34.7 | 0.95 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S052.png)
