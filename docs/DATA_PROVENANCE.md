# Data provenance

This document records, for every dataset reported in the paper, the code version that produced it and its status. All times are Pacific Standard Time. All data derive from PhysioNet EEGMMIDB v1.0.0 decoder output; no synthetic jitter is used.

## Commits

| commit | what it is |
|---|---|
| `3e98bcb` | Earlier commit. Most of the closed-loop code (sim_logger, evaluate_sim, compare_stages, mitigator_core, fold_decoders, home_arm, jitter_mitigator and most scripts) had not yet been committed. |
| `cd2cf10` | First commit of the complete pipeline used for the reported results, 2026-12-20 approx. 09:56 (tag `v3-data`). |

**`+dirty` tags.** Sessions record the git commit of the code that produced them. Runs write to tracked log files in `runs/` (`index.csv`, `collect_log.txt`, `eval_log.jsonl`, `train_log.jsonl`) and create untracked output directories, so the working tree is marked dirty once the first session is written. Inspection of `git status` on 2026-12-20 confirmed that only log and output files differed; no source files were modified. These logs are no longer tracked.

**Code version by file modification time.** Every file in `src/bci_pipeline/bci_pipeline/` was last saved by 2026-12-19 14:44. `jitter_core.py`, `train_reducer.py`, `train_mitigator.py`, `evaluate_sim.py`, `compare_stages.py` and `summarize_subjects.py` were all changed at 14:44 that day (direction precision metric, movement limit `min_move` in tuning). `run_subjects_twin.sh` and `check_twin_logs.py` were changed at 14:51. `make_paper_figures.py` was changed at 20:19 (figures only). This attribution is based on file modification times.

## Data sets

| data | sessions | made | tagged | actual code | status |
|---|---|---|---|---|---|
| Gazebo S001, old (moved to `runs/sim_old_code/20261218-*`) | 11: train raw R01/03/05/07/09, test raw/reduced/learned R11/R13, seed 0 | 2026-12-18 20:53 to 21:18 | `3e98bcb+dirty` | **older than `cd2cf10`** (before the Dec 19 14:44 changes) | Superseded; not reported. |
| Gazebo S001, re-run (`runs/sim/20261220-1035*` to `20261220-1108*`) | 5 train (20261220-103502 to 104421) + 6 test (20261220-105627 to 110813) | 2026-12-20 10:35 to 11:10 | `cd2cf10+dirty` (dirty = log files only) | `cd2cf10` | Current |
| Aborted S001 test sessions (`runs/sim_aborted/`) | test raw R11, R13 and a partial reduced R11 | 2026-12-20 10:48 to 10:53 | `cd2cf10+dirty` | `cd2cf10`, but made right after a mitigator was trained on old + new sessions mixed | Excluded |
| Gazebo S002 (`runs/sim/20261220-*`) | 11, same layout | 2026-12-20 about 10:00 to 10:28 | `cd2cf10+dirty` (dirty = log files only) | `cd2cf10` | Current |
| Twin executed (`runs_twin/`) | 1166 kept (106 subjects x 11) | 2026-12-19 14:58 to 18:22 | `3e98bcb+dirty` | `cd2cf10` (all sessions made after the last src change) | Current |
| Twin imagined (`runs_twin_imagined/`) | 1166 (106 x 11) | 2026-12-19 20:22 to 23:13 | `3e98bcb+dirty` | `cd2cf10` | Current |
| Twin check of S001 (`runs_twin_val/`) | 6: test raw/reduced/learned R11/R13 | 2026-12-20 about 09:57 | `cd2cf10` (1 clean, 5 `+dirty`) | `cd2cf10`, but it used the **Gazebo S001 models trained on the older code** | Consistency check only |

Excluded subjects everywhere: S088, S092, S100.

### Rows in `index.csv` with no session folder

- `runs/index.csv`: 44 rows. These are early sessions with injected synthetic jitter, from a preliminary pipeline version (2026-12-18 17:38 to 19:45, conditions `jittered` / `reduced` / `learned`, seeds 0 and 1). Their session folders were removed; these rows are excluded.
- `runs_twin/index.csv`: 110 rows. These are the first S001 to S010 twin pass (from 2026-12-18 21:38), redone later. Their session folders were deleted by `run_subjects_twin.sh`; these rows are excluded. When analysing `index.csv` directly, retain only the latest row for each (subject, split, condition, run).

## Models

| file(s) | made by |
|---|---|
| `models/csp_lda_S###.joblib`, `models/jitter_reducer_S###.json` | Executed decoders and Butterworth reducers. S001's decoder was used in Gazebo and in the twin. The other subjects' were trained by the twin run. S002's were reused by the S002 Gazebo run. |
| `models/imagined/` | Imagined decoders and reducers (twin imagined run). |
| `models/twin/`, `models/twin_imagined/` | Mitigators trained on **twin** logs. |
| `models/imagined/jitter_mitigator_S002*.json` | Trained on **Gazebo** imagined S002 logs (`runs_gazebo_imagined/`), code `8081937`. |
| `models/jitter_mitigator_S001*.json` | Retrained 2026-12-20 10:56 on the 5 re-run Gazebo S001 training sessions, `cd2cf10`, with the movement limit. (The Dec 18 version, trained on older code without the limit, was overwritten.) |
| `models/jitter_mitigator_S002*.json` | Trained on Gazebo S002 logs with `cd2cf10`. |
| `models/folds/` | Out-of-fold decoders, 4 blocks per training run. |

## Results

| file(s) | from | status |
|---|---|---|
| `results/sim_mitigation_S001.*`, `results/sim_stats_S001.*` | Gazebo S001 re-run, evaluated 2026-12-20 about 11:10 with `cd2cf10` | Current (the Dec 18 versions were overwritten) |
| `results/jitter_reducer_S001.*` | Phase 5 reducer training, 2026-12-18 about 20:53, older code | Produced by an earlier code version; not reported |
| `results/sim_mitigation_S002.*`, `results/sim_stats_S002.*` | Gazebo S002, `cd2cf10` | Current |
| `results/twin_subjects/` (summary 2026-12-19 18:22) | Twin executed, 106 subjects | Current |
| `results/twin_subjects_imagined/` (summary 2026-12-19 23:13) | Twin imagined, 106 subjects | Current |
| `results/figures/fig2-4*.{png,svg}` | Executed 2026-12-19 20:19, imagined 23:14 | Current |
| `results/twin_val_v3/` | Twin run with the Gazebo S001 models | Consistency check only |
| `results/twin_subjects/S###/jitter_reducer_S###.md` | Per-subject four-condition table (raw / decision / command / both). Open loop, commanded velocity, no soft limits, no direction precision. Note: the footer of these files reads "S001" for every subject owing to a labelling error in `train_reducer`; the table contents are subject-specific. | Side table only |

## Twin vs Gazebo checks

**S001, same models in both (old Gazebo models, older code), 2026-12-20 09:57:** the primary metrics matched. Twin / Gazebo correct direction: raw 16.7 / 16.7, Butterworth 14.8 / 13.7, learned 17.3 / 17.4. Learned latency 1.47 / 1.49 s.

**S001, old Gazebo run vs twin, each training its own mitigator:** learned did not match (twin 25.2 % correct direction and 0.93 s latency, old Gazebo 17.4 % and 1.49 s). The classifiers matched (CV balanced accuracy 0.397 vs 0.405), but the output stage was tuned differently (twin: hard output, threshold 0.4, 0.30 Hz; old Gazebo: hard, 0.5, 0.50 Hz). The old Gazebo mitigator (made 2026-12-18 21:04) had no `min_move` limit in its objective.

**S001 re-run on `cd2cf10` vs twin, each training its own mitigator:** matched. With the clean 5 training sessions, Gazebo picked the same output stage as the twin (hard, threshold 0.4, 0.30 Hz). Gazebo / twin, raw / Butterworth / learned:
- correct direction %: 16.6 / 16.7, 15.2 / 14.8, 24.5 / 25.2
- direction precision: 0.41 / 0.41, 0.42 / 0.42, 0.54 / 0.55
- false starts per min: 12.1 / 12.1, 8.9 / 8.9, 8.4 / 7.9
- latency s: 2.39 / 2.37, 2.65 / 2.65, **1.39 / 0.93** (the one remaining gap; latency only counts cues that were reached, so n is small)

So the S001 mismatch came from the older code. Note: an aborted attempt that trained on old + new sessions mixed picked hard 0.5 / 0.50 Hz again, which is why earlier sessions were moved out of `runs/sim/` before retraining.

**S002, each simulator training its own mitigator, both on `cd2cf10`:** matched. Gazebo / twin learned: correct direction 28.4 / 26.9 %, precision 0.68 / 0.64, false starts 4.4 / 4.9 per min, latency 2.26 / 2.45 s. Same output stage chosen (soft, 0.30 Hz). S002's arm sits at the pan soft limit for long stretches; the arm was outside the limits 0 % of the time.

**S002, imagined task, each simulator training its own mitigator (2026-12-20 12:59 to 13:25, code `8081937`):** matched. This is the first imagined-task check in Gazebo. Both simulators chose the same output stage (hard output, threshold 0.4, 0.30 Hz) and the classifier CV matched (balanced accuracy 0.223 Gazebo, 0.221 twin). Gazebo / twin, raw / Butterworth / learned, measured joint velocity:
- correct direction %: 20.4 / 20.6, 18.2 / 18.2, 17.7 / 18.5
- direction precision: 0.41 / 0.41, 0.41 / 0.41, 0.39 / 0.36
- false starts per min: 11.2 / 11.2, 7.3 / 7.3, 12.2 / 13.2
- latency s: 1.89 / 1.88, 0.96 / 0.97, **0.93 / 0.35** (the largest gap again; only 5 to 8 trials reach the cue)
- RMS jerk: 142.4 / 107.4, 30.0 / 22.9, 28.7 / 24.3 (twin about 25 % lower, as on the executed task)

**Limitations.**
- Jerk and SPARC transfer less reliably from the twin (raw jerk about 25 % lower in the twin). Keep them as secondary metrics for the twin results.
- Learned mitigators trained on twin logs matched Gazebo-trained ones on S001 (re-run) and S002, executed task, and on S002 imagined, on the same code. Learned latency differs most (S001 0.46 s, S002 0.19 s, S002 imagined 0.58 s); it is measured on few trials.
- Imagined task: the output stage fell back to "hard output, widest cutoff" for about 39 subjects (S005, S006, S009, S011, S014, S017, S020, S030, S040, S044, S046, S048, S052, S053, S055, S059, S060, S065, S070, S073, S074, S076, S077, S079, S080, S083, S084, S086, S089, S090, S093, S096, S097, S099, S102, S104, S105, S109). These subjects are reported separately.
- In Gazebo, decision accuracy can differ slightly between conditions on the same run (S001 R11 old run: 0.37 / 0.38 / 0.40). Use the offline replay (Section B) for like-for-like ablations.

## Additional datasets, 2026-12-20 (offline twin unless noted)

Code: every script below was committed before its full run. Session tags marked `+dirty` were caused only by untracked result folders or the next script waiting to be committed, not by code changes (the repo's dirty check counts untracked files too).

| data | where | made | tagged | what it is |
|---|---|---|---|---|
| RQ2 ablation sessions | `runs_twin_rq2/`, `runs_twin_rq2_imagined/` (4 test sessions x 106 subjects each) | 11:34 (S001 test), 11:40 to 11:46 | `dc919d8` (S001 test), then `dc919d8+dirty` (dirty = the uncommitted R02 scripts) | Decision filter only and command stage only, each subject's trained Phase 5 settings. Raw / both / learned come from `runs_twin*/`. |
| RQ2 summaries | `results/twin_rq2/`, `results/twin_rq2_imagined/` | 11:43, 11:46 | committed in `fdb199f` | Five conditions side by side, paired stats over 106 subjects. Recomputed raw / both / learned match the earlier reports exactly (max deviation 0). |
| R02 rest sessions | `runs_twin_r02/`, `runs_twin_r02_imagined/` (5 sessions x 106 subjects each) | 11:50 to 11:59 | `fdb199f+dirty` (dirty = untracked `results/twin_r02/` from the S001 test) | R02 (eyes-closed baseline, all rest, never used in training) under raw / decision / command / both / learned. |
| R02 summaries | `results/twin_r02/`, `results/twin_r02_imagined/` | 11:54, 11:59 | committed in `be08b8b` | False starts per minute during sustained rest. Caveat: eyes closed, decoder rest training data is eyes open. |
| RQ3 sweep | `results/twin_rq3/`, `results/twin_rq3_imagined/` (`sweep.csv`, `pairs.json`, `provenance.json`) | about 12:05 | see `provenance.json` (code `0bb140e`) | 27 decision-filter settings x 106 subjects, in memory (no session folders). Each subject's trained setting reproduces the RQ2 decision sessions exactly (max deviation 0). H3 candidate pairs: 16 executed, 6 imagined (Bonferroni over 351 pairs). |
| Confound check | `results/confound_check/`, `results/confound_check_imagined/` | about 12:14 | code `d8ad860` | 5-class decoders (unchanged) vs new per-task 3-class decoders on the test runs, window level. |
| Limitation figure | `results/confound_check/fig_5class_vs_3class.{png,svg,pdf}`, copy in `docs/figures/` | about 12:24 | made by `scripts/make_confound_figure.py` from the confound summaries | 5-class vs 3-class accuracy (panel A) and cross-task calls (panel B), 106 subjects, 95 % bootstrap CI. |
| Per-stage latency | `results/latency_gazebo/` | about 12:15 | code `d8ad860` | From the current Gazebo S001 re-run and S002 test sessions. |
| PSD figure | `results/psd/` (`fig1_psd.png`) | about 12:15 | code `d8ad860` | Raw EEG spectra, S001 to S010, R01 / R02 / R03. |
| RQ1 analysis | `results/rq1/` (`operating_points.csv`, `fits.json`, `summary.md`, `fig_rq1.*`), copy of the figure in `docs/figures/` | about 12:38 | `scripts/rq1_analysis.py` | 212 operating points (106 subjects x 2 tasks, raw decoder, test runs) from `runs_twin*/`. Hinge and isotonic fits, 2000-subject bootstrap. |
| RQ1 within subjects | `results/rq1_within/` (`summary.md`, `summary.json`, `fig_rq1_within.*`), copy in `docs/figures/` | about 12:48 | `scripts/rq1_within.py` | Kappa vs motion across the 27 RQ3 settings inside each subject x task. |
| RQ2 paper tables | `results/rq2_paper/` (tables 1 to 4, `fig_rq2.*`), copy in `docs/figures/` | about 12:53 | `scripts/rq2_tables.py` | Built from `results/twin_rq2*/` and `results/twin_r02*/`. No new sessions. |
| **Gazebo imagined S002** | sessions `runs_gazebo_imagined/sim/20261220-1259*` to `-1323*` (5 train, 6 test); mitigator `models/imagined/jitter_mitigator_S002*.json`; results `results/gazebo_imagined/` | 12:59 to 13:25 | train `8081937`, test `8081937+dirty` (dirty = `docs/figures/Figure1_methods_flowchart.*` and `make_flowchart.py`, saved about 13:03 during the run; no code changed) | `TASK=imagined SUBJECT=2 ./scripts/run_phase6.sh`. Imagined decoder and reducer from the twin imagined run, not retrained. Matched the twin (see "Twin vs Gazebo checks"). |

Notes:
- LDLJ can be inf / NaN when the arm barely moves (divide by a peak velocity near 0, `jitter_core.py:376` overflow warning). Summaries skip NaN.
- Confound check result (executed / imagined): within-task balanced accuracy 5-class vs 3-class, left/right 0.381 vs 0.613 and 0.230 vs 0.476; fists/feet 0.557 vs 0.663 and 0.406 vs 0.492 (all p < 1e-11). The 5-class decoder labels 52 % / 62 % of left/right cue windows as fists/feet. During rest, false calls name fists/feet in both kinds of run (own-task share 0.35 in left/right runs, 0.71 in fists/feet runs), which points to a bias toward fists/feet more than to run identity. All other results use the 5-class decoders; this is reported as a known limitation.
- Latency: the decoder (cue to first correct decision, including the 2 s window) is about 2 s and dominates; mapper about 0.01 s; Butterworth command stage about 0.32 s; arm about 0 s (velocity mode). Only 12 to 20 of 30 trials per condition reach every stage, and the trial sets differ between conditions.
- PSD: 60 Hz line ratio ranges from about 1 to over 5000 across S001 to S010 (supports the notch); eyes-closed alpha is 1.1 to 4.1 times eyes-open.

