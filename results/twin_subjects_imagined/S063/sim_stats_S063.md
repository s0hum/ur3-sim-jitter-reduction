# Fair comparison and trial-level statistics - S063 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.908 | 132.3 | -2.62 | 11.8 | 0.27 | 36.2 | 24.4 | 9.8 | 23.5 | 1.31 |
| Butterworth, Phase 5 params | 0.839 | 0.4 | -2.05 | 7.5 | 0.24 | 26.6 | 19.1 | 9.8 | 8.5 | 1.07 |
| Butterworth, re-tuned on the same sim logs | 0.864 | 0.8 | -2.27 | 9.0 | 0.26 | 30.0 | 20.9 | 9.3 | 10.9 | 1.81 |
| learned, command history only | 0.720 | 0.1 | -1.76 | 1.5 | 0.50 | 2.4 | 1.0 | 1.5 | 0.7 | 0.13 |
| learned, decoder probs only | 0.712 | 0.0 | -1.58 | 0.0 | 0.00 | 0.8 | 0.8 | 0.0 | 0.0 | nan |
| learned, probs + command (deployed) | 0.714 | 0.1 | -1.70 | 0.0 | 0.00 | 0.5 | 0.5 | 1.0 | 0.0 | nan |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.121 | [-0.204, -0.050] | ✓ |
| learned - reduced | correct direction % | -1.467 | [-3.817, +0.000] |  |
| learned - reduced | direction precision | +nan | [+nan, +nan] |  |
| learned - reduced | moving during cue % | -16.498 | [-27.791, -6.728] | ✗ |
| learned - reduced | wrong direction % | -15.032 | [-26.412, -5.326] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.200 | [-0.367, -0.067] | ✓ |
| learned - reduced | RMS jerk | -5.947 | [-11.541, -1.008] | ✓ |
| learned - raw | tracking NRMSE | -0.167 | [-0.238, -0.099] | ✓ |
| learned - raw | correct direction % | -11.954 | [-18.747, -6.072] | ✗ |
| learned - raw | direction precision | -0.167 | [-0.500, +0.000] |  |
| learned - raw | moving during cue % | -34.920 | [-47.229, -23.273] | ✗ |
| learned - raw | wrong direction % | -22.966 | [-32.827, -13.710] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.567 | [-0.867, -0.300] | ✓ |
| learned - raw | RMS jerk | -104.403 | [-128.398, -81.121] | ✓ |
| reduced - raw | tracking NRMSE | -0.046 | [-0.149, +0.063] |  |
| reduced - raw | correct direction % | -10.487 | [-17.875, -3.944] | ✗ |
| reduced - raw | direction precision | -0.256 | [-0.577, +0.103] |  |
| reduced - raw | moving during cue % | -18.422 | [-33.220, -3.496] | ✗ |
| reduced - raw | wrong direction % | -7.935 | [-23.157, +7.998] |  |
| reduced - raw | latency s | +nan | [+nan, +nan] |  |
| reduced - raw | false starts / trial | -0.367 | [-0.700, -0.033] | ✓ |
| reduced - raw | RMS jerk | -98.456 | [-122.740, -75.122] | ✓ |

One subject (S063), two held-out runs, simulation only.
