# Fair comparison and trial-level statistics - S033 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.837 | 116.9 | -3.03 | 40.7 | 0.75 | 54.5 | 13.8 | 9.3 | 16.2 | 1.00 |
| Butterworth, Phase 5 params | 0.796 | 1.5 | -2.46 | 37.4 | 0.76 | 49.6 | 12.2 | 12.7 | 11.4 | 1.09 |
| Butterworth, re-tuned on the same sim logs | 0.782 | 0.9 | -2.40 | 36.2 | 0.75 | 48.0 | 11.8 | 13.2 | 10.4 | 1.42 |
| learned, command history only | 0.687 | 0.1 | -2.10 | 0.2 | 0.52 | 0.3 | 0.2 | 2.0 | 0.0 | 3.46 |
| learned, decoder probs only | 0.710 | 0.2 | -2.20 | 15.2 | 0.79 | 19.7 | 4.5 | 4.4 | 3.2 | 2.25 |
| learned, probs + command (deployed) | 0.750 | 0.3 | -2.18 | 22.7 | 0.67 | 33.6 | 10.9 | 8.8 | 4.1 | 1.31 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.028 | [-0.128, +0.076] |  |
| learned - reduced | correct direction % | -18.700 | [-30.373, -7.364] | ✗ |
| learned - reduced | direction precision | +0.035 | [-0.112, +0.188] |  |
| learned - reduced | moving during cue % | -20.317 | [-35.858, -4.524] | ✗ |
| learned - reduced | wrong direction % | -1.617 | [-11.880, +9.345] |  |
| learned - reduced | latency s | +0.995 | [-0.030, +2.078] |  |
| learned - reduced | false starts / trial | -0.433 | [-0.833, -0.100] | ✓ |
| learned - reduced | RMS jerk | -7.809 | [-15.311, -0.729] | ✓ |
| learned - raw | tracking NRMSE | -0.065 | [-0.164, +0.036] |  |
| learned - raw | correct direction % | -23.996 | [-35.106, -12.543] | ✗ |
| learned - raw | direction precision | -0.089 | [-0.288, +0.085] |  |
| learned - raw | moving during cue % | -27.564 | [-43.922, -11.135] | ✗ |
| learned - raw | wrong direction % | -3.568 | [-14.627, +7.981] |  |
| learned - raw | latency s | +0.949 | [+0.224, +1.750] | ✗ |
| learned - raw | false starts / trial | -0.300 | [-0.567, -0.033] | ✓ |
| learned - raw | RMS jerk | -95.841 | [-112.205, -80.305] | ✓ |
| reduced - raw | tracking NRMSE | -0.038 | [-0.086, +0.009] |  |
| reduced - raw | correct direction % | -5.296 | [-9.246, -1.362] | ✗ |
| reduced - raw | direction precision | +0.002 | [-0.069, +0.072] |  |
| reduced - raw | moving during cue % | -7.247 | [-11.731, -2.871] | ✗ |
| reduced - raw | wrong direction % | -1.951 | [-5.379, +1.315] |  |
| reduced - raw | latency s | +0.166 | [-0.333, +0.551] |  |
| reduced - raw | false starts / trial | +0.133 | [-0.133, +0.467] |  |
| reduced - raw | RMS jerk | -88.032 | [-104.725, -71.883] | ✓ |

One subject (S033), two held-out runs, simulation only.
