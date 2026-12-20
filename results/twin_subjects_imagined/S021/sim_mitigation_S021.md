# Sim-in-the-loop jitter mitigation - S021

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.245; probsonly bal. acc 0.227; cmdonly bal. acc 0.274
- output: hard, threshold 0.4, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.005 | 138.5 | -2.67 | -17.6 | 19.6 | 0.37 | 52.9 | 33.3 | 12.1 | 27.7 | 1.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.883 | 19.7 | -2.00 | -11.3 | 12.9 | 0.37 | 31.0 | 18.1 | 3.3 | 4.8 | 1.22 | 0.0 |
| learned mitigator (this phase) | 0.783 | 13.5 | -2.38 | -9.5 | 10.1 | 0.46 | 20.8 | 10.7 | 6.5 | 5.0 | 0.55 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S021.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.008 | 183.4 | -2.80 | -18.0 | 19.6 | 0.37 | 52.9 | 33.3 | 12.1 | 27.7 | 1.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.883 | 26.1 | -2.01 | -11.5 | 12.9 | 0.37 | 31.0 | 18.1 | 3.3 | 4.8 | 1.22 | – |
| learned mitigator (this phase) | 0.783 | 18.0 | -2.38 | -9.5 | 10.1 | 0.46 | 20.8 | 10.7 | 6.5 | 5.0 | 0.55 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.006 | 148.9 | -2.66 | -17.5 | 19.6 | 0.37 | 52.9 | 33.3 | 12.1 | 27.7 | 1.00 | – |
| Butterworth command reducer only | 0.933 | 1.1 | -2.23 | -10.8 | 14.9 | 0.33 | 44.5 | 29.5 | 13.5 | 12.9 | 1.77 | – |
| learned: command history only | 0.693 | 0.2 | -2.08 | -8.5 | 0.4 | 1.00 | 0.4 | 0.0 | 0.5 | 0.0 | 1.62 | – |
| learned: decoder probs only | 0.742 | 0.1 | -1.72 | -8.1 | 8.6 | 0.52 | 16.4 | 7.8 | 1.9 | 0.2 | 1.61 | – |
| learned: probs + command (deployed) | 0.826 | 0.4 | -2.13 | -8.6 | 22.9 | 0.53 | 44.1 | 21.1 | 7.9 | 7.6 | 0.07 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S021.png)
