# Sim-in-the-loop jitter mitigation - S033

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.458; probsonly bal. acc 0.498; cmdonly bal. acc 0.396
- output: soft, low-pass 0.50 Hz (0.25 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.837 | 108.7 | -3.03 | -17.4 | 40.6 | 0.75 | 54.5 | 13.8 | 9.3 | 16.2 | 1.00 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.803 | 20.5 | -2.32 | -11.8 | 35.2 | 0.74 | 47.1 | 11.9 | 10.2 | 8.0 | 1.53 | 0.0 |
| learned mitigator (this phase) | 0.755 | 6.9 | -2.36 | -10.1 | 15.9 | 0.50 | 26.0 | 10.1 | 4.4 | 3.6 | 2.73 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S033.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.838 | 144.1 | -3.03 | -18.0 | 40.6 | 0.75 | 54.5 | 13.8 | 9.3 | 16.2 | 1.00 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.803 | 27.1 | -2.33 | -11.9 | 35.3 | 0.74 | 47.3 | 12.0 | 10.2 | 8.0 | 1.52 | – |
| learned mitigator (this phase) | 0.755 | 9.2 | -2.36 | -10.2 | 15.9 | 0.50 | 25.9 | 10.1 | 4.4 | 3.6 | 2.73 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.837 | 116.9 | -3.03 | -17.4 | 40.7 | 0.75 | 54.5 | 13.8 | 9.3 | 16.2 | 1.00 | – |
| Butterworth command reducer only | 0.796 | 1.5 | -2.46 | -10.3 | 37.4 | 0.76 | 49.6 | 12.2 | 12.7 | 11.4 | 1.09 | – |
| learned: command history only | 0.687 | 0.1 | -2.10 | -7.0 | 0.2 | 0.52 | 0.3 | 0.2 | 2.0 | 0.0 | 3.46 | – |
| learned: decoder probs only | 0.710 | 0.2 | -2.20 | -7.8 | 15.2 | 0.79 | 19.7 | 4.5 | 4.4 | 3.2 | 2.25 | – |
| learned: probs + command (deployed) | 0.750 | 0.3 | -2.18 | -8.5 | 22.7 | 0.67 | 33.6 | 10.9 | 8.8 | 4.1 | 1.31 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S033.png)
