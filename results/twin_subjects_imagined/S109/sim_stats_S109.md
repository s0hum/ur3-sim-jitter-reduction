# Fair comparison and trial-level statistics - S109 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.106 | 179.8 | -2.96 | 15.6 | 0.22 | 69.3 | 53.7 | 11.2 | 41.9 | 1.24 |
| Butterworth, Phase 5 params | 1.022 | 0.5 | -2.25 | 7.7 | 0.14 | 52.3 | 44.6 | 14.6 | 11.9 | 0.90 |
| Butterworth, re-tuned on the same sim logs | 1.022 | 0.5 | -2.25 | 7.7 | 0.14 | 52.3 | 44.6 | 14.6 | 11.9 | 0.90 |
| learned, command history only | 0.709 | 0.0 | nan | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.747 | 2.4 | -1.63 | 1.7 | 0.30 | 5.5 | 3.8 | 2.9 | 1.0 | 0.36 |
| learned, probs + command (deployed) | 0.821 | 3.5 | -1.87 | 2.5 | 0.11 | 12.8 | 10.3 | 7.3 | 2.4 | 0.82 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.219 | [-0.306, -0.135] | ✓ |
| learned - reduced | correct direction % | -8.979 | [-16.412, -2.545] | ✗ |
| learned - reduced | direction precision | -0.070 | [-0.274, +0.065] |  |
| learned - reduced | moving during cue % | -40.526 | [-52.139, -28.995] | ✗ |
| learned - reduced | wrong direction % | -31.547 | [-43.888, -19.941] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.300 | [-0.633, +0.067] |  |
| learned - reduced | RMS jerk | -20.686 | [-28.281, -12.727] | ✓ |
| learned - raw | tracking NRMSE | -0.369 | [-0.429, -0.310] | ✓ |
| learned - raw | correct direction % | -14.530 | [-22.936, -6.553] | ✗ |
| learned - raw | direction precision | -0.018 | [-0.249, +0.278] |  |
| learned - raw | moving during cue % | -65.447 | [-76.235, -54.012] | ✗ |
| learned - raw | wrong direction % | -50.917 | [-61.780, -40.009] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.400 | [-0.733, -0.067] | ✓ |
| learned - raw | RMS jerk | -157.099 | [-173.953, -140.299] | ✓ |
| reduced - raw | tracking NRMSE | -0.150 | [-0.242, -0.054] | ✓ |
| reduced - raw | correct direction % | -5.552 | [-14.477, +4.062] |  |
| reduced - raw | direction precision | -0.034 | [-0.204, +0.138] |  |
| reduced - raw | moving during cue % | -24.921 | [-37.710, -11.693] | ✗ |
| reduced - raw | wrong direction % | -19.370 | [-33.591, -4.445] | ✓ |
| reduced - raw | latency s | +0.304 | [-1.004, +1.612] |  |
| reduced - raw | false starts / trial | -0.100 | [-0.500, +0.300] |  |
| reduced - raw | RMS jerk | -136.413 | [-154.524, -118.474] | ✓ |

One subject (S109), two held-out runs, simulation only.
