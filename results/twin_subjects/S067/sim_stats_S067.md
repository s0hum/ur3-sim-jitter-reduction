# Fair comparison and trial-level statistics - S067 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.25 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.763 | 39.4 | -2.08 | 3.4 | 0.33 | 10.7 | 7.2 | 1.5 | 1.5 | 1.56 |
| Butterworth, Phase 5 params | 0.759 | 0.3 | -1.73 | 2.7 | 0.29 | 10.0 | 7.3 | 1.5 | 0.7 | 2.34 |
| Butterworth, re-tuned on the same sim logs | 0.759 | 0.3 | -1.73 | 2.7 | 0.29 | 10.0 | 7.3 | 1.5 | 0.7 | 2.34 |
| learned, command history only | 1.197 | 3.6 | -2.46 | 24.9 | 0.25 | 96.2 | 71.3 | 2.4 | 5.1 | 0.77 |
| learned, decoder probs only | 1.022 | 4.2 | -2.18 | 15.3 | 0.21 | 51.4 | 36.1 | 6.8 | 2.4 | 1.52 |
| learned, probs + command (deployed) | 0.755 | 2.4 | -1.71 | 1.6 | 0.30 | 6.2 | 4.7 | 2.9 | 1.2 | 1.31 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.007 | [-0.061, +0.045] |  |
| learned - reduced | correct direction % | -0.778 | [-4.833, +1.798] |  |
| learned - reduced | direction precision | -0.153 | [-1.000, +0.431] |  |
| learned - reduced | moving during cue % | -3.651 | [-11.736, +2.202] |  |
| learned - reduced | wrong direction % | -2.872 | [-11.255, +3.717] |  |
| learned - reduced | latency s | +nan | [+nan, +nan] |  |
| learned - reduced | false starts / trial | +0.067 | [-0.067, +0.233] |  |
| learned - reduced | RMS jerk | -1.482 | [-5.284, +1.242] |  |
| learned - raw | tracking NRMSE | -0.005 | [-0.058, +0.045] |  |
| learned - raw | correct direction % | -1.762 | [-6.483, +1.193] |  |
| learned - raw | direction precision | -0.170 | [-1.000, +0.431] |  |
| learned - raw | moving during cue % | -4.605 | [-12.883, +1.653] |  |
| learned - raw | wrong direction % | -2.843 | [-10.888, +3.640] |  |
| learned - raw | latency s | +nan | [+nan, +nan] |  |
| learned - raw | false starts / trial | +0.067 | [-0.067, +0.233] |  |
| learned - raw | RMS jerk | -14.157 | [-26.423, -3.778] | ✓ |
| reduced - raw | tracking NRMSE | +0.001 | [-0.008, +0.012] |  |
| reduced - raw | correct direction % | -0.983 | [-2.183, +0.000] |  |
| reduced - raw | direction precision | -0.023 | [-0.049, +0.000] |  |
| reduced - raw | moving during cue % | -0.954 | [-2.804, +0.609] |  |
| reduced - raw | wrong direction % | +0.029 | [-1.196, +1.229] |  |
| reduced - raw | latency s | +nan | [+nan, +nan] |  |
| reduced - raw | false starts / trial | +0.000 | [+0.000, +0.000] |  |
| reduced - raw | RMS jerk | -12.675 | [-24.242, -2.580] | ✓ |

One subject (S067), two held-out runs, simulation only.
