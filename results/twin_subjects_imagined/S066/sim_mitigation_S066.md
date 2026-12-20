# Sim-in-the-loop jitter mitigation - S066

> **TWIN DATA.** These sessions come from `sim_twin`, the offline stand-in, not from Gazebo. They test the code path; do not report these numbers.

Source: **twin**. Held-out PhysioNet runs [12, 14] replayed through the main decoder (never trained on them). No synthetic jitter: the jitter is the decoder's own output on real EEG. Repeats [0]; values are mean ± sd across repeats (each = mean over runs). Real-time factor of the sim: 1.00. 

## Learned mitigator

- trained on 5 logged twin sessions (training runs [1, 4, 6, 8, 10], repeats [0], real decoder output, each run decoded by a decoder that never saw it)
- arm response identified from /joint_states: delay 0 ms, tau 10 ms (R² 1.000)
- classifier (leave-one-run-out CV): probs + command bal. acc 0.226; probsonly bal. acc 0.284; cmdonly bal. acc 0.201
- output: hard, threshold 0.3, low-pass 0.30 Hz (0.15 × decision Nyquist)

## A. Closed loop in the sim: measured joint velocity (/joint_states)

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.954 | 119.2 | -2.84 | -17.5 | 10.6 | 0.18 | 51.5 | 41.0 | 11.7 | 19.6 | 2.25 | 0.0 |
| Butterworth reducer + decision filter (Phase 5) | 0.899 | 20.3 | -2.24 | -11.3 | 8.7 | 0.16 | 45.8 | 37.0 | 13.1 | 11.7 | 1.23 | 0.0 |
| learned mitigator (this phase) | 0.921 | 26.4 | -2.54 | -11.8 | 17.4 | 0.37 | 48.7 | 31.3 | 15.9 | 13.8 | 0.77 | 0.0 |

Same sessions, commanded velocity at the controller (comparable to `results/jitter_reducer_S066.md`):

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.956 | 158.0 | -3.02 | -18.3 | 10.6 | 0.18 | 51.5 | 41.0 | 11.7 | 19.6 | 2.25 | – |
| Butterworth reducer + decision filter (Phase 5) | 0.900 | 26.9 | -2.24 | -11.5 | 8.7 | 0.16 | 45.8 | 37.1 | 13.1 | 11.7 | 1.23 | – |
| learned mitigator (this phase) | 0.921 | 34.9 | -2.54 | -12.0 | 17.5 | 0.37 | 48.8 | 31.4 | 15.9 | 13.8 | 0.77 | – |

## B. Offline replay of the logged raw test sessions (ablations)

Each stage replayed on the identical logged real decoder output, then passed through the arm response fitted on these sessions (delay 0 ms, tau 10 ms, R² 1.000).

| condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ | outside soft limits % ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.955 | 128.3 | -2.84 | -17.5 | 10.6 | 0.18 | 51.5 | 41.0 | 11.7 | 19.6 | 2.25 | – |
| Butterworth command reducer only | 0.897 | 1.0 | -2.26 | -10.2 | 9.0 | 0.17 | 45.2 | 36.2 | 13.1 | 11.9 | 1.23 | – |
| learned: command history only | 0.838 | 0.4 | -2.10 | -8.8 | 5.3 | 0.23 | 28.7 | 23.4 | 8.4 | 8.1 | 0.97 | – |
| learned: decoder probs only | 1.053 | 0.3 | -2.31 | -5.9 | 27.4 | 0.35 | 75.4 | 48.0 | 8.9 | 7.9 | 0.00 | – |
| learned: probs + command (deployed) | 1.047 | 0.4 | -2.37 | -7.8 | 24.4 | 0.33 | 71.8 | 47.4 | 11.2 | 10.3 | 0.00 | – |

Metrics: jitter_core.evaluate on pan + lift joint velocity against the cue (/bci/true_label), over the replayed run (+1 s). SPARC/LDLJ per cue (+1 s decoder lag); none of them were optimised except NRMSE, jerk and reversals (training cost). Single subject, simulation only.

![example](sim_mitigation_S066.png)
