# Fair comparison and trial-level statistics - S080 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.2 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.917 | 154.0 | -2.40 | 34.9 | 0.42 | 69.3 | 34.5 | 7.3 | 29.3 | 0.94 |
| Butterworth, Phase 5 params | 0.842 | 2.0 | -2.23 | 32.2 | 0.44 | 58.6 | 26.4 | 16.6 | 17.5 | 0.94 |
| Butterworth, re-tuned on the same sim logs | 0.818 | 1.2 | -2.18 | 31.4 | 0.45 | 55.4 | 23.9 | 15.1 | 14.1 | 0.92 |
| learned, command history only | 0.716 | 2.5 | -1.83 | 0.8 | 0.29 | 2.5 | 1.8 | 2.9 | 1.5 | 0.85 |
| learned, decoder probs only | 0.810 | 2.8 | -1.79 | 8.6 | 0.25 | 20.1 | 11.5 | 3.9 | 0.2 | 2.16 |
| learned, probs + command (deployed) | 0.827 | 3.9 | -2.89 | 7.9 | 0.26 | 22.0 | 14.1 | 5.4 | 2.4 | 2.34 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.090 | [-0.177, -0.003] | ✓ |
| learned - reduced | correct direction % | -24.650 | [-37.161, -13.098] | ✗ |
| learned - reduced | direction precision | +0.000 | [-0.333, +0.333] |  |
| learned - reduced | moving during cue % | -39.839 | [-52.623, -27.466] | ✗ |
| learned - reduced | wrong direction % | -15.189 | [-25.638, -6.256] | ✓ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | -0.267 | [-0.500, -0.033] | ✓ |
| learned - reduced | RMS jerk | -12.506 | [-21.196, -3.679] | ✓ |
| learned - raw | tracking NRMSE | -0.164 | [-0.253, -0.067] | ✓ |
| learned - raw | correct direction % | -32.831 | [-45.863, -20.139] | ✗ |
| learned - raw | direction precision | +0.043 | [-0.212, +0.318] |  |
| learned - raw | moving during cue % | -64.539 | [-76.089, -52.250] | ✗ |
| learned - raw | wrong direction % | -31.708 | [-43.578, -20.638] | ✓ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | -0.267 | [-0.533, +0.000] |  |
| learned - raw | RMS jerk | -124.157 | [-144.273, -103.780] | ✓ |
| reduced - raw | tracking NRMSE | -0.074 | [-0.140, -0.004] | ✓ |
| reduced - raw | correct direction % | -8.181 | [-15.866, -1.086] | ✗ |
| reduced - raw | direction precision | +0.044 | [-0.019, +0.116] |  |
| reduced - raw | moving during cue % | -24.700 | [-35.055, -14.157] | ✗ |
| reduced - raw | wrong direction % | -16.519 | [-25.404, -8.286] | ✓ |
| reduced - raw | latency s | +0.946 | [+0.402, +1.469] | ✗ |
| reduced - raw | false starts / trial | +0.000 | [-0.300, +0.300] |  |
| reduced - raw | RMS jerk | -111.651 | [-132.659, -90.675] | ✓ |

One subject (S080), two held-out runs, simulation only.
