# RQ1 add-on: decoder quality vs motion within subjects

Source: the RQ3 sweep (27 decision-filter settings per subject x task, same EEG and decoder, offline twin). x = Cohen's kappa of the filtered decision stream. For each subject x task: Spearman rho and linear slope across the 27 settings. Across subjects: median rho, share of subjects whose rho points the "better" way, Wilcoxon signed-rank p of rho against 0, median slope with bootstrap 95 % CI (subjects resampled).

**Caveat:** a filter setting also changes the motion directly (dwell and smoothing add delay whatever the decisions are), so this measures how well filtered-decision kappa predicts motion, not decoder quality alone.

## executed

| motion metric | subjects | median rho | share in the better direction | Wilcoxon p | median slope (per 1.0 kappa) [95 % CI] |
|---|---|---|---|---|---|
| correct direction % | 106 | +0.83 | 97 % | 2.3e-18 | +49.88 [+45.65, +53.24] |
| false starts / min | 106 | +0.67 | 6 % | 1.5e-18 | +26.45 [+20.67, +35.83] |
| latency (s) | 106 | -0.72 | 83 % | 2.8e-15 | -3.33 [-3.68, -3.05] |
| direction precision | 105 | +0.07 | 55 % | 0.022 | +0.07 [-0.02, +0.18] |
| SPARC | 106 | -0.59 | 10 % | 6.4e-17 | -1.73 [-2.05, -1.43] |

## imagined

| motion metric | subjects | median rho | share in the better direction | Wilcoxon p | median slope (per 1.0 kappa) [95 % CI] |
|---|---|---|---|---|---|
| correct direction % | 106 | +0.65 | 89 % | 1.7e-16 | +67.27 [+52.97, +84.91] |
| false starts / min | 106 | +0.62 | 15 % | 9.4e-14 | +38.28 [+28.59, +48.22] |
| latency (s) | 106 | -0.26 | 69 % | 1.3e-06 | -3.24 [-4.90, -1.86] |
| direction precision | 106 | +0.25 | 71 % | 1.8e-06 | +0.42 [+0.10, +0.51] |
| SPARC | 106 | -0.35 | 23 % | 1.4e-09 | -1.79 [-2.91, -1.37] |

Figure: `fig_rq1_within.png`. Subjects with too little variation across settings (fewer than 8 valid points or a constant metric) are left out of that metric.
