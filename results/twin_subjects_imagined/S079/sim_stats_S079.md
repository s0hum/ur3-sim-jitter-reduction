# Fair comparison and trial-level statistics - S079 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.996 | 156.3 | -3.08 | 26.0 | 0.43 | 60.0 | 34.0 | 13.5 | 31.5 | 0.43 |
| Butterworth, Phase 5 params | 0.918 | 2.0 | -2.46 | 24.6 | 0.46 | 53.7 | 29.1 | 18.2 | 19.1 | 0.29 |
| Butterworth, re-tuned on the same sim logs | 0.895 | 1.2 | -2.31 | 24.2 | 0.48 | 50.9 | 26.7 | 15.9 | 15.7 | 0.38 |
| learned, command history only | 1.146 | 9.7 | -2.82 | 20.4 | 0.25 | 80.6 | 60.2 | 17.7 | 37.2 | 0.87 |
| learned, decoder probs only | 0.697 | 0.5 | -1.56 | 0.6 | 1.00 | 0.6 | 0.0 | 0.5 | 0.0 | 0.00 |
| learned, probs + command (deployed) | 0.737 | 3.3 | -1.92 | 2.3 | 0.44 | 5.3 | 3.0 | 5.6 | 1.0 | 0.91 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.096 | [-0.171, -0.021] | ✓ |
| learned - reduced | correct direction % | -29.826 | [-43.121, -17.575] | ✗ |
| learned - reduced | direction precision | +0.074 | [-0.665, +0.717] |  |
| learned - reduced | moving during cue % | -45.199 | [-58.122, -32.529] | ✗ |
| learned - reduced | wrong direction % | -15.373 | [-25.832, -6.341] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.367 | [-0.700, +0.000] |  |
| learned - reduced | RMS jerk | -9.340 | [-16.901, -1.835] | ✓ |
| learned - raw | tracking NRMSE | -0.263 | [-0.332, -0.196] | ✓ |
| learned - raw | correct direction % | -24.754 | [-33.764, -16.551] | ✗ |
| learned - raw | direction precision | +0.086 | [-0.241, +0.557] |  |
| learned - raw | moving during cue % | -56.580 | [-67.281, -45.661] | ✗ |
| learned - raw | wrong direction % | -31.826 | [-42.867, -21.687] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.667 | [-1.067, -0.233] | ✓ |
| learned - raw | RMS jerk | -135.034 | [-151.208, -119.179] | ✓ |
| reduced - raw | tracking NRMSE | -0.167 | [-0.229, -0.103] | ✓ |
| reduced - raw | correct direction % | +5.072 | [-4.630, +15.949] |  |
| reduced - raw | direction precision | +0.102 | [-0.043, +0.253] |  |
| reduced - raw | moving during cue % | -11.381 | [-24.480, +2.358] |  |
| reduced - raw | wrong direction % | -16.453 | [-25.103, -8.302] | ✓ |
| reduced - raw | latency s | +0.723 | [+0.340, +1.135] | ✗ |
| reduced - raw | false starts / trial | -0.300 | [-0.667, +0.067] |  |
| reduced - raw | RMS jerk | -125.693 | [-142.546, -108.581] | ✓ |

One subject (S079), two held-out runs, simulation only.
