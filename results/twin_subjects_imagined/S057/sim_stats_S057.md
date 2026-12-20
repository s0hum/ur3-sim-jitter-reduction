# Fair comparison and trial-level statistics - S057 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.022 | 155.0 | -2.49 | 13.5 | 0.17 | 71.6 | 58.2 | 6.5 | 30.5 | 1.49 |
| Butterworth, Phase 5 params | 0.912 | 0.5 | -2.15 | 9.5 | 0.15 | 52.7 | 43.2 | 12.6 | 14.8 | 2.00 |
| Butterworth, re-tuned on the same sim logs | 0.971 | 1.0 | -2.24 | 11.3 | 0.16 | 62.0 | 50.7 | 15.4 | 18.6 | 1.61 |
| learned, command history only | 1.038 | 9.2 | -2.50 | 16.9 | 0.21 | 73.9 | 57.0 | 19.1 | 32.4 | 1.91 |
| learned, decoder probs only | 0.707 | 1.1 | -1.60 | 1.7 | 0.75 | 2.3 | 0.6 | 1.4 | 0.5 | 1.99 |
| learned, probs + command (deployed) | 0.759 | 3.4 | -2.00 | 3.3 | 0.20 | 8.9 | 5.6 | 7.5 | 3.1 | 1.78 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.190 | [-0.263, -0.114] | ✓ |
| learned - reduced | correct direction % | -7.493 | [-15.945, -1.050] | ✗ |
| learned - reduced | direction precision | -0.001 | [-0.002, +0.000] |  |
| learned - reduced | moving during cue % | -42.711 | [-54.903, -30.328] | ✗ |
| learned - reduced | wrong direction % | -35.218 | [-47.332, -23.292] | ✓ |
| learned - reduced | latency s | +1.127 | [-1.900, +3.860] |  |
| learned - reduced | false starts / trial | -0.333 | [-0.633, -0.067] | ✓ |
| learned - reduced | RMS jerk | -10.768 | [-20.208, -1.370] | ✓ |
| learned - raw | tracking NRMSE | -0.274 | [-0.324, -0.224] | ✓ |
| learned - raw | correct direction % | -12.339 | [-20.905, -5.372] | ✗ |
| learned - raw | direction precision | +0.069 | [-0.139, +0.316] |  |
| learned - raw | moving during cue % | -66.762 | [-76.354, -56.646] | ✗ |
| learned - raw | wrong direction % | -54.423 | [-64.280, -44.590] | ✓ |
| learned - raw | latency s | +1.587 | [+0.120, +2.860] | ✗ |
| learned - raw | false starts / trial | -0.100 | [-0.367, +0.200] |  |
| learned - raw | RMS jerk | -132.890 | [-148.846, -117.822] | ✓ |
| reduced - raw | tracking NRMSE | -0.084 | [-0.147, -0.023] | ✓ |
| reduced - raw | correct direction % | -4.847 | [-10.907, +2.637] |  |
| reduced - raw | direction precision | -0.009 | [-0.098, +0.096] |  |
| reduced - raw | moving during cue % | -24.051 | [-33.243, -14.629] | ✗ |
| reduced - raw | wrong direction % | -19.205 | [-28.671, -9.118] | ✓ |
| reduced - raw | latency s | +0.263 | [-0.726, +1.294] |  |
| reduced - raw | false starts / trial | +0.233 | [-0.167, +0.633] |  |
| reduced - raw | RMS jerk | -122.122 | [-137.987, -106.509] | ✓ |

One subject (S057), two held-out runs, simulation only.
