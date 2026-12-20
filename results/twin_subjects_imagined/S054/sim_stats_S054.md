# Fair comparison and trial-level statistics - S054 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.919 | 147.7 | -2.69 | 32.1 | 0.56 | 57.2 | 25.1 | 17.1 | 31.3 | 1.69 |
| Butterworth, Phase 5 params | 0.869 | 1.9 | -2.28 | 26.3 | 0.54 | 49.2 | 22.8 | 14.1 | 18.9 | 1.97 |
| Butterworth, re-tuned on the same sim logs | 0.858 | 1.1 | -2.25 | 24.3 | 0.53 | 47.2 | 22.8 | 12.7 | 16.0 | 2.12 |
| learned, command history only | 0.710 | 0.0 | -1.67 | 0.0 | nan | 0.0 | 0.0 | 0.0 | 0.0 | nan |
| learned, decoder probs only | 0.990 | 0.9 | -2.28 | 20.3 | 0.26 | 76.7 | 56.4 | 9.8 | 14.5 | 1.96 |
| learned, probs + command (deployed) | 0.990 | 1.1 | -2.32 | 19.9 | 0.27 | 74.5 | 54.6 | 12.7 | 17.7 | 2.15 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.044 | [-0.030, +0.123] |  |
| learned - reduced | correct direction % | -11.971 | [-21.513, -1.801] | ✗ |
| learned - reduced | direction precision | -0.243 | [-0.431, -0.045] | ✗ |
| learned - reduced | moving during cue % | +0.867 | [-12.294, +14.983] |  |
| learned - reduced | wrong direction % | +12.838 | [+2.099, +24.189] | ✗ |
| learned - reduced | latency s | +0.370 | [-0.034, +0.748] |  |
| learned - reduced | false starts / trial | -0.033 | [-0.333, +0.267] |  |
| learned - reduced | RMS jerk | +1.846 | [-8.086, +11.722] |  |
| learned - raw | tracking NRMSE | -0.014 | [-0.092, +0.068] |  |
| learned - raw | correct direction % | -19.196 | [-29.785, -8.104] | ✗ |
| learned - raw | direction precision | -0.268 | [-0.444, -0.087] | ✗ |
| learned - raw | moving during cue % | -10.406 | [-24.050, +3.562] |  |
| learned - raw | wrong direction % | +8.790 | [-2.436, +20.379] |  |
| learned - raw | latency s | +0.564 | [-0.420, +1.478] |  |
| learned - raw | false starts / trial | -0.367 | [-0.733, -0.033] | ✓ |
| learned - raw | RMS jerk | -108.402 | [-125.286, -92.729] | ✓ |
| reduced - raw | tracking NRMSE | -0.058 | [-0.088, -0.029] | ✓ |
| reduced - raw | correct direction % | -7.225 | [-10.774, -3.588] | ✗ |
| reduced - raw | direction precision | -0.013 | [-0.069, +0.045] |  |
| reduced - raw | moving during cue % | -11.273 | [-16.738, -5.705] | ✗ |
| reduced - raw | wrong direction % | -4.048 | [-7.889, -0.262] | ✓ |
| reduced - raw | latency s | +0.826 | [+0.549, +1.210] | ✗ |
| reduced - raw | false starts / trial | -0.333 | [-0.633, +0.000] |  |
| reduced - raw | RMS jerk | -110.247 | [-127.516, -93.699] | ✓ |

One subject (S054), two held-out runs, simulation only.
