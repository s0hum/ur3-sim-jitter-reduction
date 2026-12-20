# RQ2 ablation across subjects (imagined task, offline twin)

106 subjects with all five conditions (106 found). Held-out runs, real decoder output, no synthetic jitter. Offline twin with the Gazebo-fitted arm (checked against Gazebo on S001 and S002, executed task). Metrics on the arm's joint velocity, mean over the test runs per subject. Decision filter and command stage use each subject's trained Phase 5 parameters, so "both stages" is the existing `reduced` condition.

Consistency check: recomputed raw / reduced / learned values differ from the per-subject reports by at most 0 (correct dir % and false starts/min).

## Mean across subjects

| condition | correct dir % | direction precision | latency s | false starts/min | moving during cues % | wrong dir % | NRMSE | reversals/min | SPARC |
|---|---|---|---|---|---|---|---|---|---|
| raw decoder output | 20.4 | 0.35 | 1.27 | 10.5 | 57.0 | 36.6 | 0.953 | 25.0 | -2.82 |
| decision filter only | 17.3 | 0.36 | 1.28 | 6.5 | 45.8 | 28.6 | 0.906 | 11.0 | -2.55 |
| Butterworth command stage only | 17.9 | 0.35 | 1.32 | 14.3 | 49.4 | 31.4 | 0.899 | 15.7 | -2.46 |
| both stages (Phase 5) | 15.7 | 0.35 | 1.42 | 8.7 | 42.3 | 26.6 | 0.886 | 9.7 | -2.22 |
| learned mitigator | 12.1 | 0.34 | 1.42 | 9.1 | 30.9 | 18.8 | 0.818 | 8.7 | -2.34 |

## Paired differences across subjects

Mean of the per-subject difference, 95 % bootstrap CI over subjects, Wilcoxon signed-rank p, Holm-corrected p over the three primary metrics (correct dir %, direction precision, latency), and how many subjects moved in the better direction.

### decision - raw

| metric | mean diff | 95 % CI | p | Holm p | better |
|---|---|---|---|---|---|
| correct dir % | -3.159 | [-3.703, -2.627] | 0.000 | 0.000 | 8/106 |
| direction precision | +0.008 | [-0.004, +0.019] | 0.067 | 0.134 | 62/106 |
| latency s | +0.012 | [-0.110, +0.130] | 0.334 | 0.334 | 42/105 |
| false starts/min | -3.993 | [-4.885, -3.098] | 0.000 | – | 84/106 |
| moving during cues % | -11.211 | [-12.584, -9.903] | 0.000 | – | 0/106 |
| wrong dir % | -8.052 | [-9.181, -6.953] | 0.000 | – | 102/106 |
| NRMSE | -0.047 | [-0.053, -0.040] | 0.000 | – | 105/106 |
| reversals/min | -14.006 | [-15.695, -12.398] | 0.000 | – | 106/106 |
| SPARC | +0.270 | [+0.197, +0.347] | 0.000 | – | 83/106 |

### command - raw

| metric | mean diff | 95 % CI | p | Holm p | better |
|---|---|---|---|---|---|
| correct dir % | -2.514 | [-2.826, -2.213] | 0.000 | 0.000 | 4/106 |
| direction precision | +0.000 | [-0.005, +0.005] | 0.732 | 0.732 | 50/106 |
| latency s | +0.050 | [-0.071, +0.164] | 0.018 | 0.036 | 34/106 |
| false starts/min | +3.886 | [+3.097, +4.691] | 0.000 | – | 18/106 |
| moving during cues % | -7.679 | [-8.479, -6.949] | 0.000 | – | 0/106 |
| wrong dir % | -5.165 | [-5.841, -4.535] | 0.000 | – | 101/106 |
| NRMSE | -0.054 | [-0.059, -0.049] | 0.000 | – | 105/106 |
| reversals/min | -9.338 | [-10.407, -8.347] | 0.000 | – | 106/106 |
| SPARC | +0.362 | [+0.305, +0.419] | 0.000 | – | 96/106 |

### reduced - raw

| metric | mean diff | 95 % CI | p | Holm p | better |
|---|---|---|---|---|---|
| correct dir % | -4.706 | [-5.345, -4.067] | 0.000 | 0.000 | 4/106 |
| direction precision | +0.002 | [-0.011, +0.016] | 0.792 | 0.792 | 53/106 |
| latency s | +0.151 | [-0.005, +0.301] | 0.015 | 0.030 | 35/105 |
| false starts/min | -1.737 | [-2.688, -0.838] | 0.001 | – | 64/106 |
| moving during cues % | -14.710 | [-16.078, -13.442] | 0.000 | – | 0/106 |
| wrong dir % | -10.003 | [-11.208, -8.877] | 0.000 | – | 104/106 |
| NRMSE | -0.067 | [-0.074, -0.060] | 0.000 | – | 105/106 |
| reversals/min | -15.306 | [-16.844, -13.875] | 0.000 | – | 106/106 |
| SPARC | +0.598 | [+0.523, +0.675] | 0.000 | – | 103/106 |

### reduced - decision

| metric | mean diff | 95 % CI | p | Holm p | better |
|---|---|---|---|---|---|
| correct dir % | -1.547 | [-1.821, -1.277] | 0.000 | 0.000 | 11/106 |
| direction precision | -0.005 | [-0.010, -0.001] | 0.005 | 0.005 | 37/106 |
| latency s | +0.139 | [+0.049, +0.224] | 0.000 | 0.000 | 23/105 |
| false starts/min | +2.256 | [+1.784, +2.733] | 0.000 | – | 16/106 |
| moving during cues % | -3.499 | [-3.979, -3.032] | 0.000 | – | 2/106 |
| wrong dir % | -1.952 | [-2.403, -1.517] | 0.000 | – | 93/106 |
| NRMSE | -0.020 | [-0.024, -0.018] | 0.000 | – | 101/106 |
| reversals/min | -1.300 | [-1.743, -0.907] | 0.000 | – | 57/106 |
| SPARC | +0.329 | [+0.284, +0.371] | 0.000 | – | 101/106 |

### reduced - command

| metric | mean diff | 95 % CI | p | Holm p | better |
|---|---|---|---|---|---|
| correct dir % | -2.192 | [-2.706, -1.689] | 0.000 | 0.000 | 18/106 |
| direction precision | +0.002 | [-0.010, +0.014] | 0.487 | 0.487 | 55/106 |
| latency s | +0.086 | [-0.033, +0.200] | 0.013 | 0.025 | 34/105 |
| false starts/min | -5.623 | [-6.522, -4.771] | 0.000 | – | 97/106 |
| moving during cues % | -7.031 | [-8.075, -6.053] | 0.000 | – | 4/106 |
| wrong dir % | -4.838 | [-5.754, -3.970] | 0.000 | – | 97/106 |
| NRMSE | -0.013 | [-0.019, -0.007] | 0.000 | – | 69/106 |
| reversals/min | -5.967 | [-6.795, -5.192] | 0.000 | – | 104/106 |
| SPARC | +0.237 | [+0.178, +0.299] | 0.000 | – | 87/106 |

### learned - reduced

| metric | mean diff | 95 % CI | p | Holm p | better |
|---|---|---|---|---|---|
| correct dir % | -3.591 | [-5.051, -2.129] | 0.000 | 0.000 | 33/106 |
| direction precision | -0.014 | [-0.043, +0.014] | 0.400 | 0.801 | 51/105 |
| latency s | -0.001 | [-0.182, +0.183] | 0.839 | 0.839 | 49/98 |
| false starts/min | +0.408 | [-0.916, +1.879] | 0.619 | – | 56/106 |
| moving during cues % | -11.404 | [-15.044, -7.817] | 0.000 | – | 33/106 |
| wrong dir % | -7.813 | [-10.526, -5.253] | 0.000 | – | 74/106 |
| NRMSE | -0.068 | [-0.086, -0.051] | 0.000 | – | 81/106 |
| reversals/min | -1.032 | [-2.349, +0.374] | 0.005 | – | 68/106 |
| SPARC | -0.112 | [-0.201, -0.026] | 0.030 | – | 38/105 |

Simulation only (offline twin), healthy subjects, offline replay.
