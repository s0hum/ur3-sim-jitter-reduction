# Fair comparison and trial-level statistics - S040 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 1.003 | 153.7 | -2.53 | 14.5 | 0.30 | 54.2 | 39.7 | 9.3 | 28.8 | 1.31 |
| Butterworth, Phase 5 params | 0.935 | 1.0 | -2.07 | 15.3 | 0.32 | 50.4 | 35.1 | 15.1 | 14.5 | 1.38 |
| Butterworth, re-tuned on the same sim logs | 0.935 | 1.0 | -2.07 | 15.3 | 0.32 | 50.4 | 35.1 | 15.1 | 14.5 | 1.38 |
| learned, command history only | 1.195 | 10.0 | -2.59 | 22.1 | 0.23 | 96.5 | 74.4 | 24.4 | 38.1 | 0.09 |
| learned, decoder probs only | 0.893 | 3.7 | -2.89 | 7.7 | 0.20 | 31.7 | 23.9 | 8.8 | 1.7 | 1.74 |
| learned, probs + command (deployed) | 0.966 | 4.5 | -2.32 | 10.6 | 0.20 | 43.6 | 32.9 | 13.2 | 2.7 | 0.40 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.163 | [-0.223, -0.099] | ✓ |
| learned - reduced | correct direction % | -15.535 | [-25.156, -7.194] | ✗ |
| learned - reduced | direction precision | -0.292 | [-0.537, -0.077] | ✗ |
| learned - reduced | moving during cue % | -49.606 | [-62.502, -36.009] | ✗ |
| learned - reduced | wrong direction % | -34.071 | [-46.239, -22.520] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.400 | [-0.967, +0.133] |  |
| learned - reduced | RMS jerk | -10.787 | [-18.442, -2.893] | ✓ |
| learned - raw | tracking NRMSE | -0.219 | [-0.289, -0.146] | ✓ |
| learned - raw | correct direction % | -14.808 | [-23.251, -7.314] | ✗ |
| learned - raw | direction precision | -0.308 | [-0.460, -0.164] | ✗ |
| learned - raw | moving during cue % | -51.596 | [-65.101, -37.437] | ✗ |
| learned - raw | wrong direction % | -36.788 | [-49.730, -24.210] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.067 | [-0.467, +0.300] |  |
| learned - raw | RMS jerk | -108.016 | [-133.772, -82.543] | ✓ |
| reduced - raw | tracking NRMSE | -0.056 | [-0.085, -0.027] | ✓ |
| reduced - raw | correct direction % | +0.727 | [-1.664, +3.164] |  |
| reduced - raw | direction precision | +0.003 | [-0.038, +0.040] |  |
| reduced - raw | moving during cue % | -1.991 | [-6.912, +3.142] |  |
| reduced - raw | wrong direction % | -2.717 | [-7.633, +2.241] |  |
| reduced - raw | latency s | -0.025 | [-0.607, +0.449] |  |
| reduced - raw | false starts / trial | +0.333 | [-0.233, +0.867] |  |
| reduced - raw | RMS jerk | -97.228 | [-125.380, -69.900] | ✓ |

One subject (S040), two held-out runs, simulation only.
