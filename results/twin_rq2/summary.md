# RQ2 ablation across subjects (executed task, offline twin)

106 subjects with all five conditions (106 found). Held-out runs, real decoder output, no synthetic jitter. Offline twin with the Gazebo-fitted arm (checked against Gazebo on S001 and S002, executed task). Metrics on the arm's joint velocity, mean over the test runs per subject. Decision filter and command stage use each subject's trained Phase 5 parameters, so "both stages" is the existing `reduced` condition.

Consistency check: recomputed raw / reduced / learned values differ from the per-subject reports by at most 0 (correct dir % and false starts/min).

## Mean across subjects

| condition | correct dir % | direction precision | latency s | false starts/min | moving during cues % | wrong dir % | NRMSE | reversals/min | SPARC |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder output | 23.1 | 0.42 | 1.47 | 8.8 | 54.3 | 31.2 | 0.895 | 21.9 | -2.80 |
| decision filter only | 21.3 | 0.43 | 1.54 | 7.8 | 48.5 | 27.2 | 0.875 | 14.7 | -2.72 |
| Butterworth command stage only | 20.3 | 0.43 | 1.69 | 12.1 | 46.8 | 26.5 | 0.858 | 15.3 | -2.35 |
| both stages (Phase 5) | 19.0 | 0.43 | 1.75 | 9.8 | 43.4 | 24.4 | 0.853 | 12.1 | -2.27 |
| learned mitigator | 18.2 | 0.44 | 1.49 | 7.7 | 38.3 | 20.0 | 0.800 | 9.1 | -2.21 |

## Paired differences across subjects

Mean of the per-subject difference, 95 % bootstrap CI over subjects, Wilcoxon signed-rank p, Holm-corrected p over the three primary metrics (correct dir %, direction precision, latency), and how many subjects moved in the better direction.

### decision - raw

| metric | mean diff | 95 % CI | p | Holm p | better |
|---|---|---|---|---|---|
| correct dir % | -1.798 | [-2.276, -1.355] | 0.000 | 0.000 | 12/106 |
| direction precision | +0.008 | [+0.002, +0.014] | 0.001 | 0.001 | 61/106 |
| latency s | +0.076 | [-0.005, +0.153] | 0.000 | 0.000 | 19/106 |
| false starts/min | -0.997 | [-1.611, -0.398] | 0.003 | – | 58/106 |
| moving during cues % | -5.799 | [-6.758, -4.886] | 0.000 | – | 2/106 |
| wrong dir % | -4.001 | [-4.689, -3.346] | 0.000 | – | 93/106 |
| NRMSE | -0.021 | [-0.025, -0.017] | 0.000 | – | 92/106 |
| reversals/min | -7.242 | [-8.444, -6.115] | 0.000 | – | 96/106 |
| SPARC | +0.086 | [+0.030, +0.142] | 0.005 | – | 59/106 |

### command - raw

| metric | mean diff | 95 % CI | p | Holm p | better |
|---|---|---|---|---|---|
| correct dir % | -2.722 | [-3.023, -2.434] | 0.000 | 0.000 | 4/106 |
| direction precision | +0.006 | [+0.003, +0.010] | 0.001 | 0.001 | 67/106 |
| latency s | +0.224 | [+0.149, +0.292] | 0.000 | 0.000 | 17/106 |
| false starts/min | +3.354 | [+2.688, +4.030] | 0.000 | – | 14/106 |
| moving during cues % | -7.450 | [-7.999, -6.894] | 0.000 | – | 1/106 |
| wrong dir % | -4.728 | [-5.223, -4.233] | 0.000 | – | 104/106 |
| NRMSE | -0.038 | [-0.042, -0.034] | 0.000 | – | 106/106 |
| reversals/min | -6.616 | [-7.365, -5.903] | 0.000 | – | 105/106 |
| SPARC | +0.453 | [+0.397, +0.512] | 0.000 | – | 102/106 |

### reduced - raw

| metric | mean diff | 95 % CI | p | Holm p | better |
|---|---|---|---|---|---|
| correct dir % | -4.045 | [-4.595, -3.519] | 0.000 | 0.000 | 3/106 |
| direction precision | +0.007 | [-0.000, +0.015] | 0.020 | 0.020 | 63/106 |
| latency s | +0.285 | [+0.176, +0.386] | 0.000 | 0.000 | 18/106 |
| false starts/min | +1.080 | [+0.444, +1.715] | 0.001 | – | 32/106 |
| moving during cues % | -10.920 | [-11.790, -10.086] | 0.000 | – | 1/106 |
| wrong dir % | -6.875 | [-7.595, -6.187] | 0.000 | – | 104/106 |
| NRMSE | -0.042 | [-0.047, -0.038] | 0.000 | – | 106/106 |
| reversals/min | -9.812 | [-10.842, -8.819] | 0.000 | – | 105/106 |
| SPARC | +0.531 | [+0.470, +0.594] | 0.000 | – | 103/106 |

### reduced - decision

| metric | mean diff | 95 % CI | p | Holm p | better |
|---|---|---|---|---|---|
| correct dir % | -2.247 | [-2.540, -1.962] | 0.000 | 0.000 | 2/106 |
| direction precision | -0.001 | [-0.004, +0.003] | 0.782 | 0.782 | 49/106 |
| latency s | +0.209 | [+0.124, +0.283] | 0.000 | 0.000 | 12/106 |
| false starts/min | +2.076 | [+1.533, +2.622] | 0.000 | – | 21/106 |
| moving during cues % | -5.120 | [-5.613, -4.633] | 0.000 | – | 1/106 |
| wrong dir % | -2.874 | [-3.249, -2.495] | 0.000 | – | 103/106 |
| NRMSE | -0.021 | [-0.024, -0.019] | 0.000 | – | 104/106 |
| reversals/min | -2.570 | [-3.056, -2.110] | 0.000 | – | 87/106 |
| SPARC | +0.445 | [+0.389, +0.501] | 0.000 | – | 102/106 |

### reduced - command

| metric | mean diff | 95 % CI | p | Holm p | better |
|---|---|---|---|---|---|
| correct dir % | -1.323 | [-1.752, -0.898] | 0.000 | 0.000 | 23/106 |
| direction precision | +0.001 | [-0.005, +0.007] | 0.641 | 0.641 | 45/106 |
| latency s | +0.061 | [-0.029, +0.143] | 0.002 | 0.005 | 25/106 |
| false starts/min | -2.274 | [-2.873, -1.706] | 0.000 | – | 73/106 |
| moving during cues % | -3.470 | [-4.206, -2.756] | 0.000 | – | 12/106 |
| wrong dir % | -2.147 | [-2.634, -1.696] | 0.000 | – | 83/106 |
| NRMSE | -0.004 | [-0.007, -0.001] | 0.003 | – | 66/106 |
| reversals/min | -3.196 | [-3.783, -2.637] | 0.000 | – | 89/106 |
| SPARC | +0.078 | [+0.047, +0.111] | 0.000 | – | 73/106 |

### learned - reduced

| metric | mean diff | 95 % CI | p | Holm p | better |
|---|---|---|---|---|---|
| correct dir % | -0.771 | [-2.461, +0.982] | 0.263 | 0.526 | 45/106 |
| direction precision | +0.005 | [-0.023, +0.033] | 0.626 | 0.626 | 55/106 |
| latency s | -0.279 | [-0.405, -0.150] | 0.000 | 0.001 | 63/102 |
| false starts/min | -2.180 | [-3.186, -1.149] | 0.000 | – | 76/106 |
| moving during cues % | -5.094 | [-8.420, -1.652] | 0.005 | – | 39/106 |
| wrong dir % | -4.323 | [-6.715, -1.949] | 0.000 | – | 72/106 |
| NRMSE | -0.053 | [-0.069, -0.037] | 0.000 | – | 84/106 |
| reversals/min | -2.987 | [-4.103, -1.815] | 0.000 | – | 79/106 |
| SPARC | +0.059 | [-0.008, +0.127] | 0.017 | – | 69/106 |

Simulation only (offline twin), healthy subjects, offline replay.
