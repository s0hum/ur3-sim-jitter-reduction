# RQ1: decoder error vs arm motion (offline twin)

212 operating points: 106 subjects x executed / imagined, raw decoder output on the held-out test runs, closed loop in the offline twin (Gazebo-fitted arm), measured joint velocity. No synthetic jitter. Primary x: Cohen's kappa of the 4 Hz decisions. Bootstrap: 2000 resamples of subjects (both tasks of a subject together).

Spread of the x-axis: kappa executed -0.05 to 0.41 (median 0.15), imagined -0.07 to 0.32 (median 0.09); balanced accuracy executed 0.11 to 0.58 (median 0.32), imagined 0.10 to 0.53 (median 0.27).

## Pooled (both tasks), x = Cohen's kappa

| motion metric | Spearman rho | knee (95 % CI) | slope below → above knee | slope change (95 % CI) | ΔAIC hinge − linear | points |
|---|---|---|---|---|---|---|
| correct direction % (primary) | +0.66 (p 7.2e-28) | 0.16 [0.02, 0.26] | +67.0 → +92.6 | +25.6 [-51.24, +66.80] | +1.9 | 212 |
| false starts / min (primary) | -0.19 (p 0.0068) | 0.13 [0.02, 0.26] | -0.4 → -15.1 | -14.7 [-65.34, -6.90] | +0.9 | 212 |
| latency (s) (primary) | +0.08 (p 0.25) | 0.03 [0.02, 0.25] | -4.9 → +0.8 | +5.7 [-2.79, +14.37] | +0.3 | 212 |
| direction precision | +0.79 (p 7.3e-47) | 0.15 [0.02, 0.26] | +1.2 → +1.5 | +0.4 [-0.56, +0.90] | +1.1 | 212 |
| SPARC | +0.06 (p 0.38) | 0.02 [0.02, 0.26] | +1.7 → +0.2 | -1.4 [-5.88, +3.84] | +3.6 | 212 |
| LDLJ | +0.01 (p 0.94) | 0.14 [0.01, 0.25] | -1.1 → +0.5 | +1.6 [-4.16, +10.55] | +1.7 | 206 |

How to read it: a knee is supported when the slope-change CI excludes 0 and ΔAIC is clearly negative (about −2 or lower). The knee CI says where along the decoder-quality axis it sits. A wide knee CI means the location is uncertain even if a bend exists.

## By task, x = Cohen's kappa

### executed

| motion metric | Spearman rho | knee (95 % CI) | slope below → above knee | slope change (95 % CI) | ΔAIC hinge − linear | points |
|---|---|---|---|---|---|---|
| correct direction % | +0.70 (p 3.3e-17) | 0.07 [0.05, 0.30] | +112.7 → +82.0 | -30.7 [-184.32, +87.39] | +3.6 | 106 |
| false starts / min | -0.16 (p 0.1) | 0.12 [0.05, 0.27] | +16.6 → -15.5 | -32.1 [-104.85, -15.75] | -1.9 | 106 |
| latency (s) | -0.03 (p 0.78) | 0.29 [0.05, 0.29] | -0.4 → +1.6 | +2.0 [-14.27, +14.30] | +3.6 | 106 |
| direction precision | +0.79 (p 6.8e-24) | 0.15 [0.05, 0.30] | +1.3 → +1.5 | +0.2 [-1.53, +2.22] | +3.6 | 106 |
| SPARC | +0.08 (p 0.41) | 0.05 [0.05, 0.30] | +3.5 → +0.3 | -3.2 [-7.10, +13.00] | +3.0 | 106 |
| LDLJ | -0.03 (p 0.77) | 0.15 [0.07, 0.25] | -1.1 → +0.4 | +1.4 [-3.08, +4.65] | +2.4 | 102 |

### imagined

| motion metric | Spearman rho | knee (95 % CI) | slope below → above knee | slope change (95 % CI) | ΔAIC hinge − linear | points |
|---|---|---|---|---|---|---|
| correct direction % | +0.61 (p 5.1e-12) | 0.16 [-0.01, 0.21] | +68.7 → +125.6 | +56.9 [-160.82, +192.11] | +1.4 | 106 |
| false starts / min | -0.12 (p 0.24) | 0.05 [-0.01, 0.21] | +11.1 → -9.6 | -20.8 [-120.58, +47.15] | +2.5 | 106 |
| latency (s) | +0.05 (p 0.59) | -0.00 [-0.01, 0.15] | -15.0 → +1.0 | +16.1 [-2.68, +37.99] | -3.0 | 106 |
| direction precision | +0.79 (p 7.5e-24) | 0.18 [-0.01, 0.21] | +1.2 → +2.0 | +0.8 [-1.09, +2.36] | +0.5 | 106 |
| SPARC | +0.04 (p 0.69) | 0.11 [-0.01, 0.21] | +0.6 → -0.4 | -1.0 [-8.39, +5.42] | +3.3 | 106 |
| LDLJ | +0.07 (p 0.48) | -0.01 [-0.01, 0.19] | -8.3 → +0.3 | +8.6 [-7.80, +34.85] | +2.3 | 104 |

## Robustness: other x-axes (pooled)

### x = balanced accuracy (5 classes)

| motion metric | Spearman rho | knee (95 % CI) | slope below → above knee | slope change (95 % CI) | ΔAIC hinge − linear | points |
|---|---|---|---|---|---|---|
| correct direction % | +0.81 (p 6.7e-50) | 0.29 [0.22, 0.44] | +63.0 → +108.9 | +45.8 [+28.20, +111.89] | -6.5 | 212 |
| false starts / min | -0.09 (p 0.19) | 0.41 [0.20, 0.43] | -1.3 → -18.4 | -17.1 [-48.84, +14.24] | +2.0 | 212 |
| latency (s) | -0.04 (p 0.56) | 0.20 [0.20, 0.44] | -5.0 → +0.0 | +5.0 [-2.67, +11.34] | +1.1 | 212 |
| direction precision | +0.89 (p 1.6e-75) | 0.26 [0.20, 0.44] | +1.1 → +1.6 | +0.5 [+0.21, +1.07] | -2.0 | 212 |
| SPARC | +0.09 (p 0.17) | 0.43 [0.20, 0.44] | +0.3 → +1.5 | +1.1 [-2.87, +4.47] | +3.3 | 212 |
| LDLJ | +0.14 (p 0.04) | 0.20 [0.20, 0.43] | -4.0 → +0.5 | +4.5 [-2.43, +11.39] | +0.3 | 206 |

### x = decision accuracy

| motion metric | Spearman rho | knee (95 % CI) | slope below → above knee | slope change (95 % CI) | ΔAIC hinge − linear | points |
|---|---|---|---|---|---|---|
| correct direction % | +0.40 (p 1.5e-09) | 0.46 [0.23, 0.47] | +34.2 → +131.0 | +96.8 [-79.94, +167.50] | -2.9 | 212 |
| false starts / min | -0.28 (p 4.1e-05) | 0.26 [0.26, 0.39] | +20.7 → -21.1 | -41.8 [-63.27, -25.45] | -20.2 | 212 |
| latency (s) | +0.28 (p 4.7e-05) | 0.18 [0.18, 0.47] | -4.5 → +1.6 | +6.1 [-4.93, +13.21] | +1.1 | 212 |
| direction precision | +0.62 (p 4.6e-24) | 0.45 [0.18, 0.47] | +0.8 → +1.9 | +1.1 [-0.67, +1.92] | -2.4 | 212 |
| SPARC | +0.02 (p 0.77) | 0.26 [0.19, 0.47] | -1.2 → +0.6 | +1.8 [+0.57, +4.66] | -0.2 | 212 |
| LDLJ | -0.13 (p 0.055) | 0.34 [0.18, 0.45] | -1.3 → +0.1 | +1.4 [-8.91, +3.45] | +1.8 | 206 |

### x = decoder false activations / min of rest

| motion metric | Spearman rho | knee (95 % CI) | slope below → above knee | slope change (95 % CI) | ΔAIC hinge − linear | points |
|---|---|---|---|---|---|---|
| false starts / min | +0.59 (p 1.8e-21) | 4.88 [1.95, 10.24] | +0.3 → +0.8 | +0.5 [-0.28, +3.38] | -0.3 | 212 |

Figure: `fig_rq1.png`. Data: `operating_points.csv`. All fits: `fits.json`.
Simulation only (offline twin), healthy subjects, offline replay, 5-class decoders (see the confound check).
