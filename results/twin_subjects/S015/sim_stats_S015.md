# Fair comparison and trial-level statistics - S015 (twin)

5 training and 6 test sessions (twin). Arm response fitted on the training logs: delay 0 ms, tau 10 ms (R² 1.000).

## 1. Same data, same cost: every stage replayed on the logged real decoder output

The Butterworth command stage was re-tuned on the same twin training logs the learned models were trained on (same cost and constraint as `train_mitigator`): gate 0 s, cutoff 0.5 × decision Nyquist. Command-only stages see exactly the same input; the probs variants also read the decoder output, so they are a decision-stage method, not a pure jitter filter.

| stage | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | correct dir % ↑ | dir precision ↑ | moving in cues % ↑ | wrong dir % ↓ | false starts/min ↓ | reversals/min ↓ | latency s ↓ |
|---|---|---|---|---|---|---|---|---|---|---|
| raw decoder output (no mitigation) | 0.849 | 114.8 | -2.75 | 13.9 | 0.40 | 42.3 | 28.4 | 4.4 | 17.5 | 2.00 |
| Butterworth, Phase 5 params | 0.810 | 1.5 | -2.16 | 12.2 | 0.44 | 34.9 | 22.7 | 7.8 | 12.4 | 2.40 |
| Butterworth, re-tuned on the same sim logs | 0.821 | 2.6 | -2.26 | 12.8 | 0.43 | 37.2 | 24.4 | 9.3 | 15.0 | 2.29 |
| learned, command history only | 0.723 | 0.2 | -2.04 | 3.8 | 0.69 | 7.7 | 4.0 | 2.4 | 3.9 | 3.53 |
| learned, decoder probs only | 0.859 | 0.3 | -1.93 | 15.4 | 0.33 | 45.5 | 30.1 | 5.9 | 8.7 | 2.41 |
| learned, probs + command (deployed) | 0.898 | 0.3 | -2.00 | 18.9 | 0.33 | 54.8 | 35.9 | 5.9 | 9.9 | 1.86 |

## 2. Closed loop (measured joint velocity): paired differences over 30 cue trials

Trial = cue onset to the next cue onset, both test runs; each trial averaged over repeats first. No synthetic jitter: real decoder output only. 95 % bootstrap CI of the mean paired difference, 10 000 resamples. ✓ = CI excludes 0 in the better direction, ✗ = excludes 0 in the worse direction. Latency only exists for trials where BOTH conditions reached the cued direction, so its n is smaller (see the json).

| comparison | metric | mean difference | 95 % CI | |
|---|---|---|---|---|
| learned - reduced | tracking NRMSE | -0.022 | [-0.097, +0.056] |  |
| learned - reduced | correct direction % | +3.034 | [-5.115, +12.421] |  |
| learned - reduced | direction precision | -0.002 | [-0.218, +0.195] |  |
| learned - reduced | moving during cue % | +4.235 | [-7.941, +16.631] |  |
| learned - reduced | wrong direction % | +1.201 | [-10.078, +12.957] |  |
| learned - reduced | latency s | -0.906 | [-2.177, +0.414] |  |
| learned - reduced | false starts / trial | -0.233 | [-0.533, +0.067] |  |
| learned - reduced | RMS jerk | -1.467 | [-10.924, +7.799] |  |
| learned - raw | tracking NRMSE | -0.057 | [-0.138, +0.026] |  |
| learned - raw | correct direction % | +1.191 | [-7.623, +11.014] |  |
| learned - raw | direction precision | -0.009 | [-0.226, +0.195] |  |
| learned - raw | moving during cue % | -3.595 | [-17.166, +10.113] |  |
| learned - raw | wrong direction % | -4.786 | [-17.361, +7.895] |  |
| learned - raw | latency s | -0.686 | [-1.511, +0.157] |  |
| learned - raw | false starts / trial | +0.100 | [-0.167, +0.367] |  |
| learned - raw | RMS jerk | -81.333 | [-103.379, -58.213] | ✓ |
| reduced - raw | tracking NRMSE | -0.035 | [-0.049, -0.022] | ✓ |
| reduced - raw | correct direction % | -1.843 | [-3.505, -0.333] | ✗ |
| reduced - raw | direction precision | -0.006 | [-0.040, +0.027] |  |
| reduced - raw | moving during cue % | -7.830 | [-10.677, -5.042] | ✗ |
| reduced - raw | wrong direction % | -5.987 | [-8.804, -3.529] | ✓ |
| reduced - raw | latency s | +0.107 | [-0.397, +0.518] |  |
| reduced - raw | false starts / trial | +0.333 | [+0.067, +0.600] | ✗ |
| reduced - raw | RMS jerk | -79.866 | [-100.627, -59.701] | ✓ |

One subject (S015), two held-out runs, simulation only.
