# Table 1. Closed-loop arm motion per condition (mean [95 % CI] over subjects)

Offline twin, held-out test runs, real decoder output (no synthetic jitter), each subject's own decoder and trained stages. Primary metrics: correct direction %, direction precision, latency.

## executed (n = 106)

| condition | correct direction % ★ | direction precision ★ | latency (s) ★ | false starts / min | SPARC | reversals / min |
|---|---|---|---|---|---|---|
| raw decoder output | 23.1 [21.1, 25.1] | 0.423 [0.393, 0.454] | 1.47 [1.36, 1.57] | 8.8 [8.1, 9.4] | -2.80 [-2.87, -2.74] | 21.9 [20.5, 23.4] |
| decision filter only | 21.3 [19.4, 23.2] | 0.431 [0.399, 0.463] | 1.54 [1.43, 1.65] | 7.8 [7.1, 8.5] | -2.72 [-2.78, -2.66] | 14.7 [13.7, 15.6] |
| command stage only | 20.3 [18.5, 22.2] | 0.430 [0.399, 0.461] | 1.69 [1.57, 1.81] | 12.1 [11.2, 13.1] | -2.35 [-2.40, -2.30] | 15.3 [14.3, 16.3] |
| both stages (Butterworth + decision filter) | 19.0 [17.3, 20.8] | 0.431 [0.398, 0.463] | 1.75 [1.62, 1.88] | 9.8 [9.1, 10.6] | -2.27 [-2.32, -2.23] | 12.1 [11.3, 12.9] |
| learned mitigator | 18.2 [15.9, 20.7] | 0.435 [0.394, 0.477] | 1.49 [1.37, 1.61] | 7.7 [6.7, 8.7] | -2.21 [-2.28, -2.15] | 9.1 [8.0, 10.3] |

## imagined (n = 106)

| condition | correct direction % ★ | direction precision ★ | latency (s) ★ | false starts / min | SPARC | reversals / min |
|---|---|---|---|---|---|---|
| raw decoder output | 20.4 [18.5, 22.4] | 0.350 [0.324, 0.377] | 1.27 [1.17, 1.38] | 10.5 [9.8, 11.1] | -2.82 [-2.88, -2.76] | 25.0 [23.5, 26.6] |
| decision filter only | 17.3 [15.4, 19.2] | 0.358 [0.328, 0.389] | 1.28 [1.16, 1.41] | 6.5 [5.8, 7.2] | -2.55 [-2.60, -2.50] | 11.0 [10.0, 12.0] |
| command stage only | 17.9 [16.1, 19.8] | 0.350 [0.324, 0.377] | 1.32 [1.20, 1.44] | 14.3 [13.5, 15.2] | -2.46 [-2.51, -2.41] | 15.7 [14.7, 16.7] |
| both stages (Butterworth + decision filter) | 15.7 [14.0, 17.5] | 0.353 [0.323, 0.383] | 1.42 [1.28, 1.56] | 8.7 [8.0, 9.4] | -2.22 [-2.27, -2.18] | 9.7 [8.9, 10.5] |
| learned mitigator | 12.1 [10.1, 14.3] | 0.340 [0.305, 0.376] | 1.42 [1.26, 1.58] | 9.1 [7.8, 10.5] | -2.34 [-2.43, -2.25] | 8.7 [7.4, 10.1] |

★ primary metric.
