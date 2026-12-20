# Fair comparison and trial-level statistics - S099 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0.4 s, cutoff 0.35 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.716 | 15.5 | -2.44 | 1.1 | 0.50 | 2.9 | 1.9 | 1.0 | 0.0 | 0.00 |
| Butterworth, Phase 5 params | 0.714 | 0.2 | -1.67 | 1.3 | 0.50 | 3.4 | 2.1 | 0.5 | 0.0 | 0.00 |
| Butterworth, re-tuned on the same sim logs | 0.711 | 0.2 | -1.69 | 1.6 | 0.50 | 3.7 | 2.1 | 0.5 | 0.0 | 0.00 |
| learned, command history only | 0.708 | 0.1 | -1.71 | 1.1 | 0.50 | 2.2 | 1.1 | 0.0 | 0.0 | 0.62 |
| learned, decoder probs only | 0.918 | 0.3 | -1.89 | 14.2 | 0.27 | 40.9 | 26.8 | 2.4 | 0.2 | 0.28 |
| learned, probs + command (deployed) | 1.188 | 0.2 | -2.36 | 25.2 | 0.25 | 93.4 | 68.3 | 1.0 | 0.5 | 0.00 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | +0.091 | [+0.043, +0.144] | ✗ |
| learned - reduced | correct direction % | +1.300 | [-1.067, +4.383] |  |
| learned - reduced | direction precision | +nan | [+nan, +nan] |  |
| learned - reduced | moving during cue % | +18.515 | [+9.534, +28.679] | ✓ |
| learned - reduced | wrong direction % | +17.215 | [+8.131, +27.295] | ✗ |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.333 | [+0.167, +0.533] | ✗ |
| learned - reduced | RMS jerk | +10.586 | [+5.082, +17.159] | ✗ |
| learned - raw | tracking NRMSE | +0.087 | [+0.042, +0.136] | ✗ |
| learned - raw | correct direction % | +2.200 | [+0.000, +5.150] |  |
| learned - raw | direction precision | +nan | [+nan, +nan] |  |
| learned - raw | moving during cue % | +19.615 | [+10.651, +29.616] | ✓ |
| learned - raw | wrong direction % | +17.415 | [+8.476, +27.489] | ✗ |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | +0.333 | [+0.167, +0.533] | ✗ |
| learned - raw | RMS jerk | +10.587 | [+5.082, +17.159] | ✗ |
| reduced - raw | tracking NRMSE | -0.004 | [-0.012, +0.001] |  |
| reduced - raw | correct direction % | +0.900 | [+0.000, +2.700] |  |
| reduced - raw | direction precision | +nan | [+nan, +nan] |  |
| reduced - raw | moving during cue % | +1.100 | [+0.000, +3.100] |  |
| reduced - raw | wrong direction % | +0.200 | [+0.000, +0.600] |  |
| reduced - raw | latency s | +nan | [+nan, +nan] |  |
| reduced - raw | false starts / trial | +0.000 | [+0.000, +0.000] |  |
| reduced - raw | RMS jerk | +0.000 | [+0.000, +0.001] | ✗ |

One subject (S099), two held-out runs, simulation only.
