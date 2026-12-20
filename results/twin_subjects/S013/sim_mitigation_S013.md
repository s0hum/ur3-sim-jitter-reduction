# Sim-in-the-loop jitter mitigation - S013

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [11, 13] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 3, 5, 7, 9], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.303; probsonly bal. acc 0.341; cmdonly bal. acc 0.254
- output: hard, threshold 0.6, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.027 | 138.8 | -3.00 | -17.7 | 18.6 | 0.32 | 57.0 | 38.4 | 9.8 | 27.4 | 1.38 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.983 | 30.6 | -2.37 | -13.2 | 18.1 | 0.36 | 48.6 | 30.5 | 14.6 | 14.5 | 1.45 | 0.0 |
| learned mitigator (this phase) | 0.750 | 13.1 | -1.91 | -11.2 | 7.0 | 0.46 | 15.5 | 8.5 | 2.9 | 3.4 | 1.80 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S013.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.030 | 184.1 | -2.97 | -18.1 | 18.6 | 0.32 | 57.0 | 38.4 | 9.8 | 27.4 | 1.38 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.984 | 40.5 | -2.35 | -13.3 | 18.2 | 0.36 | 48.8 | 30.7 | 14.6 | 14.5 | 1.44 | – |
| learned mitigator (this phase) | 0.750 | 17.4 | -1.94 | -11.0 | 7.0 | 0.46 | 15.5 | 8.5 | 2.9 | 3.4 | 1.80 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.028 | 149.3 | -3.00 | -17.6 | 18.6 | 0.32 | 57.0 | 38.4 | 9.8 | 27.4 | 1.38 | – |
| Butterworth command reducer only | 0.989 | 2.4 | -2.27 | -11.4 | 17.3 | 0.33 | 50.8 | 33.5 | 14.6 | 15.8 | 1.45 | – |
| learned: command history only | 0.711 | 0.1 | -1.53 | -9.9 | 0.2 | 1.00 | 0.2 | 0.0 | 0.5 | 0.0 | 4.02 | – |
| learned: decoder probs only | 0.804 | 0.5 | -1.85 | -8.8 | 9.6 | 0.34 | 28.2 | 18.6 | 3.9 | 2.2 | 1.85 | – |
| learned: probs + command (deployed) | 0.810 | 0.6 | -1.91 | -8.7 | 10.0 | 0.29 | 28.9 | 19.0 | 6.3 | 2.7 | 0.24 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S013.png)
