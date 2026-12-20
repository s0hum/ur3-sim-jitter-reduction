# Fair comparison and trial-level statistics - S072 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.3 s, cutoff 0.15 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.893 | 123.7 | -2.73 | 33.5 | 0.57 | 56.4 | 22.8 | 12.2 | 24.7 | 1.00 |
| Butterworth, Phase 5 params | 0.822 | 0.9 | -2.08 | 33.2 | 0.62 | 51.1 | 17.9 | 11.2 | 12.8 | 0.47 |
| Butterworth, re-tuned on the same sim logs | 0.804 | 0.4 | -1.96 | 33.9 | 0.64 | 51.6 | 17.7 | 9.3 | 10.9 | 0.08 |
| learned, command history only | 0.714 | 0.9 | -2.28 | 14.4 | 0.87 | 16.6 | 2.2 | 5.4 | 3.4 | 0.66 |
| learned, decoder probs only | 0.807 | 1.2 | -2.45 | 61.2 | 0.82 | 75.2 | 14.0 | 12.7 | 9.7 | 0.20 |
| learned, probs + command (deployed) | 0.807 | 1.3 | -2.35 | 61.1 | 0.83 | 73.9 | 12.8 | 11.2 | 10.2 | 0.49 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.027 | [-0.135, +0.079] |  |
| learned - reduced | correct direction % | +23.332 | [+12.074, +34.558] | ✓ |
| learned - reduced | direction precision | +0.125 | [-0.031, +0.287] |  |
| learned - reduced | moving during cue % | +22.225 | [+6.144, +37.875] | ✓ |
| learned - reduced | wrong direction % | -1.106 | [-12.257, +9.780] |  |
| learned - reduced | latency s | +0.066 | [-0.565, +0.713] |  |
| learned - reduced | false starts / trial | -0.033 | [-0.400, +0.300] |  |
| learned - reduced | RMS jerk | -6.122 | [-18.409, +5.999] |  |
| learned - raw | tracking NRMSE | -0.097 | [-0.209, +0.013] |  |
| learned - raw | correct direction % | +14.622 | [+3.218, +26.080] | ✓ |
| learned - raw | direction precision | +0.154 | [+0.032, +0.279] | ✓ |
| learned - raw | moving during cue % | +5.338 | [-12.247, +22.399] |  |
| learned - raw | wrong direction % | -9.285 | [-21.540, +2.623] |  |
| learned - raw | latency s | -0.057 | [-0.595, +0.485] |  |
| learned - raw | false starts / trial | +0.167 | [-0.167, +0.500] |  |
| learned - raw | RMS jerk | -88.770 | [-104.279, -72.915] | ✓ |
| reduced - raw | tracking NRMSE | -0.070 | [-0.093, -0.048] | ✓ |
| reduced - raw | correct direction % | -8.710 | [-13.660, -3.852] | ✗ |
| reduced - raw | direction precision | +0.025 | [-0.036, +0.090] |  |
| reduced - raw | moving during cue % | -16.888 | [-24.971, -9.294] | ✗ |
| reduced - raw | wrong direction % | -8.178 | [-12.478, -4.186] | ✓ |
| reduced - raw | latency s | +0.110 | [-0.326, +0.460] |  |
| reduced - raw | false starts / trial | +0.200 | [-0.033, +0.433] |  |
| reduced - raw | RMS jerk | -82.648 | [-99.824, -65.622] | ✓ |

One subject (S072), two held-out runs, simulation only.
