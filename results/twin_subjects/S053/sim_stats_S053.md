# Fair comparison and trial-level statistics - S053 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.980 | 164.0 | -2.73 | 32.0 | 0.53 | 60.0 | 27.9 | 11.2 | 33.9 | 0.80 |
| Butterworth, Phase 5 params | 0.890 | 2.2 | -2.42 | 29.5 | 0.58 | 50.7 | 21.2 | 21.5 | 22.3 | 1.06 |
| Butterworth, re-tuned on the same sim logs | 0.893 | 1.1 | -2.24 | 28.4 | 0.58 | 48.7 | 20.3 | 14.6 | 18.9 | 1.23 |
| learned, command history only | 0.713 | 1.5 | -1.53 | 1.8 | 0.79 | 2.3 | 0.5 | 3.4 | 0.0 | 1.35 |
| learned, decoder probs only | 1.058 | 7.5 | -2.53 | 15.4 | 0.25 | 58.3 | 42.9 | 16.1 | 15.5 | 1.08 |
| learned, probs + command (deployed) | 1.060 | 7.7 | -2.50 | 12.4 | 0.20 | 56.7 | 44.2 | 21.0 | 17.9 | 0.76 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.091 | [-0.039, +0.221] |  |
| learned - reduced | correct direction % | -18.608 | [-28.993, -7.156] | ✗ |
| learned - reduced | direction precision | -0.375 | [-0.575, -0.153] | ✗ |
| learned - reduced | moving during cue % | -4.236 | [-21.033, +13.230] |  |
| learned - reduced | wrong direction % | +14.372 | [-1.714, +30.635] |  |
| learned - reduced | latency s | -0.340 | [-1.252, +0.835] |  |
| learned - reduced | false starts / trial | +0.033 | [-0.333, +0.367] |  |
| learned - reduced | RMS jerk | -8.444 | [-16.638, -0.116] | ✓ |
| learned - raw | tracking NRMSE | +0.020 | [-0.105, +0.147] |  |
| learned - raw | correct direction % | -22.109 | [-33.340, -9.921] | ✗ |
| learned - raw | direction precision | -0.274 | [-0.462, -0.068] | ✗ |
| learned - raw | moving during cue % | -15.194 | [-31.358, +1.717] |  |
| learned - raw | wrong direction % | +6.915 | [-9.305, +23.124] |  |
| learned - raw | latency s | +0.242 | [-0.618, +1.325] |  |
| learned - raw | false starts / trial | +0.333 | [-0.133, +0.767] |  |
| learned - raw | RMS jerk | -133.637 | [-148.205, -118.288] | ✓ |
| reduced - raw | tracking NRMSE | -0.070 | [-0.111, -0.029] | ✓ |
| reduced - raw | correct direction % | -3.501 | [-7.126, +0.349] |  |
| reduced - raw | direction precision | +0.052 | [-0.030, +0.135] |  |
| reduced - raw | moving during cue % | -10.958 | [-15.927, -5.991] | ✗ |
| reduced - raw | wrong direction % | -7.457 | [-12.404, -2.676] | ✓ |
| reduced - raw | latency s | +0.339 | [-0.004, +0.641] |  |
| reduced - raw | false starts / trial | +0.300 | [-0.267, +0.867] |  |
| reduced - raw | RMS jerk | -125.194 | [-140.850, -109.010] | ✓ |

One subject (S053), two held-out runs, simulation only.
