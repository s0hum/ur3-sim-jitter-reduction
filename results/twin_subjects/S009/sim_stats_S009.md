# Fair comparison and trial-level statistics - S009 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.794 | 82.5 | -2.07 | 9.3 | 0.56 | 16.9 | 7.7 | 5.9 | 8.2 | 1.25 |
| Butterworth, Phase 5 params | 0.776 | 1.2 | -1.75 | 7.9 | 0.64 | 12.9 | 5.0 | 4.4 | 3.2 | 1.52 |
| Butterworth, re-tuned on the same sim logs | 0.776 | 1.8 | -1.82 | 8.3 | 0.59 | 14.6 | 6.3 | 6.8 | 5.3 | 1.49 |
| learned, command history only | 0.706 | 0.1 | -1.65 | 4.9 | 0.87 | 5.6 | 0.7 | 1.5 | 0.0 | 1.40 |
| learned, decoder probs only | 1.090 | 0.2 | -2.04 | 20.0 | 0.21 | 69.7 | 49.6 | 2.0 | 1.0 | 0.00 |
| learned, probs + command (deployed) | 1.085 | 0.2 | -2.06 | 20.4 | 0.21 | 68.9 | 48.5 | 2.0 | 1.2 | 1.51 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.029 | [-0.102, +0.049] |  |
| learned - reduced | correct direction % | -4.946 | [-11.558, +0.200] |  |
| learned - reduced | direction precision | -0.343 | [-0.924, +0.400] |  |
| learned - reduced | moving during cue % | -4.748 | [-10.295, +0.098] |  |
| learned - reduced | wrong direction % | +0.198 | [-6.787, +7.971] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.233 | [-0.433, -0.033] | ✓ |
| learned - reduced | RMS jerk | -0.832 | [-7.281, +5.821] |  |
| learned - raw | tracking NRMSE | -0.033 | [-0.116, +0.057] |  |
| learned - raw | correct direction % | -6.699 | [-14.444, -0.571] | ✗ |
| learned - raw | direction precision | -0.414 | [-0.914, +0.197] |  |
| learned - raw | moving during cue % | -8.704 | [-16.264, -1.923] | ✗ |
| learned - raw | wrong direction % | -2.005 | [-10.267, +6.557] |  |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.300 | [-0.533, -0.100] | ✓ |
| learned - raw | RMS jerk | -50.278 | [-67.772, -32.700] | ✓ |
| reduced - raw | tracking NRMSE | -0.004 | [-0.021, +0.013] |  |
| reduced - raw | correct direction % | -1.753 | [-3.817, +0.114] |  |
| reduced - raw | direction precision | -0.078 | [-0.301, +0.068] |  |
| reduced - raw | moving during cue % | -3.956 | [-7.152, -0.942] | ✗ |
| reduced - raw | wrong direction % | -2.203 | [-4.607, -0.056] | ✓ |
| reduced - raw | latency s | +0.436 | [+0.208, +0.580] | ✗ |
| reduced - raw | false starts / trial | -0.067 | [-0.300, +0.133] |  |
| reduced - raw | RMS jerk | -49.446 | [-67.812, -31.789] | ✓ |

One subject (S009), two held-out runs, simulation only.
