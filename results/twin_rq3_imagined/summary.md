# RQ3 decision-filter sweep (imagined task, offline twin)

106 subjects x 27 settings (alpha (0.2, 0.5, 1.0) x threshold (0.0, 0.3, 0.5) x dwell (1, 3, 5)), decision filter only, held-out test runs, real decoder output, Gazebo-fitted twin arm. Per-subject values are means over the test runs. Full data: `sweep.csv`.

Check: the subject's own trained setting reproduces the logged RQ2 "decision" sessions to within 0 (correct dir % and false starts/min).

## Mean across subjects per setting

| setting | filtered acc % | switches/min | correct dir % | dir precision | false starts/min | SPARC | latency s |
|---|---|---|---|---|---|---|---|
| a0.2_t0.0_d1 | 25.9 | 18.1 | 17.9 | 0.36 | 5.3 | -2.52 | 1.40 |
| a0.2_t0.0_d3 | 23.9 | 15.2 | 16.4 | 0.35 | 4.1 | -2.43 | 1.42 |
| a0.2_t0.0_d5 | 21.8 | 12.5 | 14.5 | 0.34 | 3.5 | -2.47 | 1.50 |
| a0.2_t0.3_d1 | 26.6 | 19.0 | 17.3 | 0.36 | 5.9 | -2.54 | 1.41 |
| a0.2_t0.3_d3 | 24.5 | 15.3 | 16.0 | 0.35 | 4.1 | -2.44 | 1.41 |
| a0.2_t0.3_d5 | 22.3 | 12.5 | 14.0 | 0.34 | 3.5 | -2.46 | 1.52 |
| a0.2_t0.5_d1 | 36.7 | 17.5 | 10.3 | 0.37 | 5.9 | -2.57 | 1.64 |
| a0.2_t0.5_d3 | 34.9 | 13.5 | 9.3 | 0.35 | 4.1 | -2.40 | 1.64 |
| a0.2_t0.5_d5 | 33.4 | 10.5 | 8.1 | 0.34 | 3.3 | -2.32 | 1.60 |
| a0.5_t0.0_d1 | 27.1 | 26.9 | 19.8 | 0.35 | 7.9 | -2.73 | 1.34 |
| a0.5_t0.0_d3 | 25.5 | 18.7 | 18.5 | 0.35 | 5.4 | -2.55 | 1.34 |
| a0.5_t0.0_d5 | 23.3 | 14.0 | 16.0 | 0.34 | 3.6 | -2.45 | 1.38 |
| a0.5_t0.3_d1 | 27.7 | 27.7 | 19.5 | 0.35 | 8.5 | -2.75 | 1.35 |
| a0.5_t0.3_d3 | 25.9 | 18.8 | 18.2 | 0.35 | 5.4 | -2.56 | 1.36 |
| a0.5_t0.3_d5 | 23.6 | 13.9 | 15.7 | 0.34 | 3.5 | -2.43 | 1.43 |
| a0.5_t0.5_d1 | 35.7 | 28.0 | 13.6 | 0.36 | 10.0 | -2.97 | 1.46 |
| a0.5_t0.5_d3 | 34.0 | 17.7 | 12.6 | 0.35 | 5.6 | -2.55 | 1.56 |
| a0.5_t0.5_d5 | 32.1 | 12.6 | 10.8 | 0.34 | 3.6 | -2.38 | 1.63 |
| a1.0_t0.0_d1 | 27.4 | 38.6 | 20.4 | 0.35 | 10.5 | -2.82 | 1.27 |
| a1.0_t0.0_d3 | 25.8 | 19.0 | 18.6 | 0.35 | 5.5 | -2.58 | 1.28 |
| a1.0_t0.0_d5 | 23.8 | 13.1 | 15.7 | 0.34 | 3.9 | -2.43 | 1.38 |
| a1.0_t0.3_d1 | 27.8 | 39.4 | 20.2 | 0.35 | 11.2 | -2.86 | 1.27 |
| a1.0_t0.3_d3 | 26.1 | 19.0 | 18.3 | 0.35 | 5.6 | -2.58 | 1.29 |
| a1.0_t0.3_d5 | 24.1 | 12.9 | 15.6 | 0.34 | 3.9 | -2.44 | 1.38 |
| a1.0_t0.5_d1 | 34.9 | 40.4 | 14.8 | 0.35 | 14.1 | -3.17 | 1.45 |
| a1.0_t0.5_d3 | 33.3 | 18.2 | 13.5 | 0.35 | 5.9 | -2.55 | 1.42 |
| a1.0_t0.5_d5 | 31.5 | 11.8 | 11.4 | 0.34 | 3.6 | -2.39 | 1.51 |

## H3 candidates

Pairs of settings whose filtered decision accuracy differs by under 1 point with Wilcoxon p > 0.05 across subjects, but whose false starts/min or SPARC differ (Wilcoxon p, Bonferroni over all 351 pairs, < 0.05). Note: "indistinguishable" here means not detected, not proven equal.

| setting A | setting B | acc diff (pts) | acc p | false starts/min diff | p | SPARC diff | p |
|---|---|---|---|---|---|---|---|
| a0.2_t0.5_d3 | a1.0_t0.5_d1 | -0.04 | 0.51 | +9.97 | 4e-19 | -0.773 | 1.4e-17 |
| a0.2_t0.5_d3 | a0.5_t0.5_d1 | +0.76 | 0.18 | +5.86 | 5.8e-19 | -0.571 | 2.2e-15 |
| a0.5_t0.3_d1 | a1.0_t0.3_d1 | +0.12 | 0.10 | +2.70 | 1.4e-17 | -0.107 | 4.7e-05 |
| a0.2_t0.5_d5 | a1.0_t0.5_d3 | -0.07 | 0.46 | +2.56 | 1e-16 | -0.236 | 6.2e-10 |
| a0.2_t0.5_d5 | a0.5_t0.5_d3 | +0.60 | 0.44 | +2.30 | 8.7e-16 | -0.235 | 1.2e-09 |
| a0.5_t0.3_d1 | a1.0_t0.0_d1 | -0.33 | 0.11 | +1.96 | 1.2e-13 | -0.072 | 0.0027 |

6 candidate pairs in total (all pairs in `pairs.json`).

Simulation only (offline twin), healthy subjects, offline replay.
