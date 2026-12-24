# ur3-sim-jitter-reduction

**Measuring how motor-BCI decoder errors propagate into the motion of an EEG-driven robotic arm.**

This repository contains the code, trained parameters, summary results and figures that accompany the paper. EEG recordings from the PhysioNet EEG Motor Movement/Imagery Database (EEGMMIDB) are decoded by a 5-class CSP + LDA classifier and replayed in real time through ROS 2 to drive a simulated Universal Robots UR3 arm in Gazebo. The command jitter studied here is produced entirely by the decoder operating on real EEG (misclassifications, flicker between classes, false activations during rest and delayed onsets); no synthetic noise is added at any stage. Three mitigation stages are evaluated: a decision-stage filter, a Butterworth command-stage reducer, and a learned second-stage decoder. All stages are trained on out-of-fold decoder output and evaluated on held-out runs.

Developed by Sohum Gupta under the mentorship of Dr. Anirban Chakraborty, Michigan State University.

![Figure 1: methods overview](docs/figures/Figure1_methods_flowchart.png)

<sub>Figure 1. Methods overview with all parameters. An editable version is provided in [`docs/figures/Figure1_methods_flowchart.pptx`](docs/figures/Figure1_methods_flowchart.pptx); the figure is regenerated with `python3 docs/figures/make_flowchart.py`.</sub>

---

## Contents

1. [Research questions](#research-questions)
2. [Installation](#installation)
3. [Running the pipeline](#running-the-pipeline)
4. [Method and parameters](#method-and-parameters)
5. [Reproducing the results](#reproducing-the-results)
6. [Summary of results](#summary-of-results)
7. [Limitations](#limitations)
8. [Repository layout](#repository-layout)
9. [Citation](#citation)

---

## Research questions

- **RQ1.** How does real decoder error propagate into arm motion across subjects and tasks?
- **RQ2.** What does each mitigation stage contribute, and at what cost in latency, when applied to identical decoder output?
- **RQ3.** Do kinematic metrics distinguish configurations that decision accuracy cannot?

Primary metrics, fixed before the multi-subject analysis: correct-direction time (%), direction precision and latency. Secondary metrics: false starts per minute, SPARC, LDLJ, RMS jerk and NRMSE. NRMSE is treated as secondary because it favours an arm that barely moves.

---

## Installation

The pipeline has been tested on Ubuntu with ROS 2 Lyrical and Gazebo Harmonic only.

1. Clone the repository into the home directory (the scripts assume this path):
   ```bash
   git clone https://github.com/s0hum/ur3-sim-jitter-reduction.git ~/ur3-sim-jitter-reduction
   cd ~/ur3-sim-jitter-reduction
   ```
2. Install the ROS 2 dependencies and build the workspace:
   ```bash
   ./scripts/setup.sh
   sudo reboot          # only required if setup upgraded graphics or system packages
   ```
3. Download the EEG data. The script requires only `python3` with `mne` (or `curl`):
   ```bash
   ./scripts/download_data.sh            # all 106 usable subjects x 14 runs, approx. 3.5 GB
   ./scripts/download_data.sh 1 2 3      # selected subjects, approx. 35 MB each
   ```
   Files are written to `data/MNE-eegbci-data/files/eegmmidb/1.0.0/S###/S###R##.edf`. Subjects S088, S092 and S100 are excluded because of annotation and sampling-rate defects. The script checks free disk space, resumes interrupted downloads and verifies that all 14 runs are present for each subject. Set `DATA_DIR=/path` to use another location.
4. Train the decoder and the reducer for subject S001 (approx. 1 min):
   ```bash
   ./scripts/train_jitter_reducer.sh
   ```
   This writes `models/jitter_reducer_S001.json` and the held-out comparison `results/jitter_reducer_S001.md`.

Python dependencies for the EEG components are listed in `requirements.txt` (numpy, scipy, scikit-learn, mne, joblib; matplotlib for figures). Regenerating Figure 1 additionally requires python-pptx and `rsvg-convert`.

> Gazebo starts paused. Press the play button in the lower-left corner of the Gazebo window before running any pipeline.

---

## Running the pipeline

Each script starts Gazebo and the velocity controller if they are not already running, and trains any missing models first.

```bash
./scripts/run_raw.sh                       # raw decoder output, no mitigation
./scripts/run_reduced.sh                   # trained decision filter + command reducer
./scripts/run_reduced.sh decision          # ablation: decision stage only
./scripts/run_reduced.sh command           # ablation: command stage only
./scripts/run_learned.sh                   # learned mitigator (requires run_phase6.sh)
./scripts/watch_decoder.sh                 # live view: cue, decoder, command and arm state
./scripts/record.sh raw_R11                # record a run as a ROS bag
```

EEG replay is deterministic, so every condition receives identical decoder output. The simulator remains running between runs and is stopped with `pkill -f "gz sim"`.

```
eeg_decoder ─► [jitter_filter] ─► command_mapper ─/bci/cmd_clean─► [jitter_reducer | jitter_mitigator] ─► UR3
 real EEG,       decision stage     50 Hz, soft limits               command stage (trained)
 4 Hz            (trained)
```
Stages in brackets are active only in the reduced and learned conditions.

### Closed-loop data collection and the learned mitigator

```bash
./scripts/run_phase6.sh                 # full sequence below, unattended (approx. 30 min of simulation)
```
or step by step:
```bash
./scripts/collect_sim_data.sh train     # training runs 1, 3, 5, 7, 9, raw decoder output
./scripts/train_mitigator.sh            # -> models/jitter_mitigator_S001.json (+ ablation variants)
./scripts/collect_sim_data.sh test      # held-out runs 11, 13 x raw / reduced / learned
./scripts/evaluate_sim.sh               # -> results/sim_mitigation_S001.md
./scripts/compare_stages.sh             # re-tuned baseline + trial-level CIs -> results/sim_stats_S001.md
```

```
eeg_decoder ──/bci/probs──────────────────┐
     │                                     ▼
command_mapper ─/bci/cmd_clean─► jitter_mitigator ─► UR3
                                 (learned)
sim_logger records all streams + /joint_states → runs/sim/<session>/
```

### Nodes

| Node | Function | Key parameters |
|---|---|---|
| `eeg_decoder` | Replays PhysioNet runs at 160 Hz; publishes `/bci/probs` (5 classes, rest last) and `/bci/true_label` | `subject`, `runs`, `rate_hz`, `speed`, `loop` |
| `jitter_filter` | Decision-stage smoothing of the class probabilities | `mode`, `alpha`, `vote_n`, `threshold`, `dwell_k`, `params_file` |
| `command_mapper` | Maps the top class to six joint velocities at 50 Hz with soft limits | `speed`, `rate_hz`, `max_accel`, `timeout_s`, `pan_limits`, `lift_limits`, `mirror_topic` |
| `jitter_reducer` | Command-stage direction gate and Butterworth low-pass | `gate_s`, `cutoff_frac`, `order`, `params_file` |
| `jitter_mitigator` | Learned second-stage decoder, used in place of `jitter_reducer` | `params_file` |
| `sim_logger` | Logs all streams and `/joint_states` with arrival times; writes `streams.npz` and `manifest.json` per session | |

| Tool | Function |
|---|---|
| `fold_decoders` | Trains four blocked out-of-fold CSP + LDA decoders per training run, so that replayed training data contain realistic decoder errors |
| `home_arm` | Returns the arm to pan 0 rad, lift −1.57 rad before each session |
| `train_mitigator` | Identifies the arm's velocity response (delay and first-order lag) from `/joint_states`; fits a logistic-regression model on decoder-probability and command history to predict the cued class; tunes the output stage under the shared objective |
| `evaluate_sim` | Scores closed-loop sessions on measured and commanded joint velocity, and replays logged raw sessions through each stage offline |
| `compare_stages` | Re-tunes the Butterworth stage on the same logs and reports paired 95 % bootstrap CIs over cue trials |
| `sim_twin` | Offline replica of the closed loop that writes the same log format, using the arm response identified from Gazebo; used for the 106-subject experiments |
| `summarize_subjects` | Across-subject tables and paired statistics (subject as the unit of replication; Wilcoxon signed-rank and bootstrap CI) |

Messages are `std_msgs/Float32MultiArray` (decoder and filter) and `std_msgs/Float64MultiArray` (six joint velocities on `/forward_velocity_controller/commands`).

---

## Method and parameters

Values are the code defaults or the trained values for subject S001.

| Stage | Parameter | Value |
|---|---|---|
| **Data** | dataset | PhysioNet EEGMMIDB v1.0.0, 106 usable subjects |
| | channels | 21 of 64 (FC5–FC6, C5–C6, CP5–CP6), 160 Hz |
| | executed task: train / test runs | 1, 3, 5, 7, 9 / 11, 13 |
| | imagined task: train / test runs | 1, 4, 6, 8, 10 / 12, 14 |
| **Preprocessing** | band-pass | causal 4th-order Butterworth, 8–30 Hz |
| | notch | 60 Hz IIR, Q = 30 |
| | window / hop | 2 s / 0.25 s (4 Hz decisions) |
| **Decoder** | model | CSP, 8 components (Ledoit–Wolf) + shrinkage LDA |
| | classes | left fist, right fist, both fists, both feet, rest |
| **Decision filter** | mode | EMA → confidence threshold → dwell |
| | α / threshold / dwell k (S001) | 0.5 / 0.4 / 1 |
| **Command mapper** | speed / rate | 0.3 rad/s / 50 Hz |
| | mapping | left/right → shoulder pan ±; fists/feet → shoulder lift ±; rest → 0 |
| | soft limits | pan ±3.0 rad; lift −2.4 to −0.8 rad; 0.05 rad release hysteresis |
| **Command reducer** | low-pass | 2nd-order Butterworth, cutoff as a fraction of the decision Nyquist frequency |
| **Training** | out-of-fold decoding | 4 contiguous blocks per run with a guard gap |
| | objective | NRMSE + 0.15·log₁₀(jerk ratio) + 0.15·log₁₀(reversal ratio), jerk term floored |
| | constraints | ≥ 0.8 × raw correct-direction time and ≥ 0.8 × raw movement during cues |
| **Statistics** | across subjects | paired Wilcoxon signed-rank, bootstrap 95 % CI, Holm correction over the primary metrics |

**Sampling rates.** EEG 160 Hz, decisions 4 Hz, commands 50 Hz. The reducer cutoff is stored as a fraction of the decision Nyquist frequency (`cutoff_frac`), and the filter is designed against the command Nyquist frequency (`Wn = cutoff_frac · (f_dec/2) / (f_cmd/2)`), so the cutoff remains fixed relative to the decoder's output bandwidth if either rate changes. Rates are set with the `DECISION_HZ` and `CMD_HZ` environment variables.

**Training of the mitigation stages.** Each training run is divided into four blocks, and each block is decoded by a CSP + LDA model that did not see it. The full chain is then simulated offline with the same code that the ROS nodes execute (`jitter_core.py`), and the stage parameters are tuned by coordinate search. Held-out test runs are used only for evaluation.

---

## Reproducing the results

The analysis scripts require the ROS workspace to be sourced:
```bash
source /opt/ros/lyrical/setup.bash && source install/setup.bash
```

| Experiment | Command | Output |
|---|---|---|
| Closed loop, 106 subjects × executed / imagined (raw, Butterworth, learned) | `./scripts/run_subjects_twin.sh all` (`TASK=imagined` for the imagined task) | `results/twin_subjects*/` |
| Paper figures 2–4 | `python3 scripts/make_paper_figures.py [--task imagined]` | `results/figures/` |
| Gazebo validation of the offline replica (S001, S002, executed) | `./scripts/run_phase6.sh`, `SUBJECT=2 ./scripts/run_phase6.sh` | `results/sim_mitigation_S00*.md`, `results/sim_stats_S00*.md` |
| Gazebo validation (S002, imagined) | `TASK=imagined SUBJECT=2 ./scripts/run_phase6.sh` | `results/gazebo_imagined/` |
| RQ1 analysis (across and within subjects) | `python3 scripts/rq1_analysis.py`, `python3 scripts/rq1_within.py` | `results/rq1/`, `results/rq1_within/` |
| RQ2 ablation (decision stage only, command stage only) | `./scripts/run_rq2_twin.sh` | `results/twin_rq2*/` |
| RQ2 tables and figure | `python3 scripts/rq2_tables.py` | `results/rq2_paper/` |
| Sustained rest (R02, false activations) | `./scripts/run_r02_twin.sh` | `results/twin_r02*/` |
| RQ3 decision-filter sweep (27 settings) | `python3 scripts/rq3_sweep.py` | `results/twin_rq3*/` |
| 5-class vs per-task 3-class decoders | `python3 scripts/confound_check.py`, `python3 scripts/make_confound_figure.py` | `results/confound_check*/` |
| Per-stage latency (Gazebo) | `python3 scripts/stage_latency.py` | `results/latency_gazebo/` |
| Raw EEG power spectra | `python3 scripts/psd_figure.py` | `results/psd/` |

Each results directory contains a `summary.md` with the full tables and statistics. The code version and provenance of every dataset are documented in [`docs/DATA_PROVENANCE.md`](docs/DATA_PROVENANCE.md). Raw session logs are large and are not included in the repository; they are regenerated by the commands above.

---

## Summary of results

<p align="center"><img src="results/figures/fig2_mitigation_tradeoff.png" alt="Change relative to raw decoder output, per subject" width="85%"></p>

**RQ2, executed task, mean over 106 subjects (offline replica, held-out runs):**

| Condition | Correct direction % | Direction precision | Latency (s) | False starts/min | SPARC |
|---|---|---|---|---|---|
| Raw decoder output | 23.1 | 0.42 | 1.47 | 8.8 | −2.80 |
| Decision filter only | 21.3 | 0.43 | 1.54 | 7.8 | −2.72 |
| Command stage only | 20.3 | 0.43 | 1.69 | 12.1 | −2.35 |
| Both stages | 19.0 | 0.43 | 1.75 | 9.8 | −2.27 |
| Learned mitigator | 18.2 | 0.44 | 1.49 | 7.7 | −2.21 |

Imagined-task results and paired statistics are reported in `results/twin_rq2_imagined/summary.md` and `results/twin_rq2/summary.md`.

**Gazebo, subject S001, measured joint velocity, held-out runs 11 and 13:**

| Condition | Correct direction % | Direction precision | False starts/min | Latency (s) | NRMSE | SPARC |
|---|---|---|---|---|---|---|
| Raw decoder output | 16.6 | 0.41 | 12.1 | 2.39 | 0.847 | −2.76 |
| Butterworth + decision filter | 15.2 | 0.42 | 8.9 | 2.65 | 0.806 | −2.73 |
| Learned mitigator | 24.5 | 0.54 | 8.4 | 1.39 | 0.777 | −2.06 |

**Principal findings.**
- No mitigation stage changes direction precision in either task (executed 0.42 / 0.43 / 0.44, imagined 0.35 / 0.35 / 0.34 for raw / Butterworth / learned). Post-hoc mitigation alters how much and how smoothly the arm moves, not whether it moves in the intended direction.
- The Butterworth command stage improves smoothness (SPARC +0.53 executed, +0.60 imagined) at the cost of correct-direction time (−4.0 and −4.7 points) and added latency (+0.29 s and +0.15 s).
- The learned decision-stage model matches Butterworth smoothness without its latency penalty on the executed task (−0.28 s relative to Butterworth, Holm p = 0.001). This advantage does not replicate on the imagined task, where weaker decoders that drift between runs lead the model to suppress movement.
- **RQ1.** Across 212 subject × task operating points, decoder quality (Cohen's κ) predicts correct-direction movement (Spearman ρ = +0.66) and direction precision (ρ = +0.79) but not smoothness or latency. A hinge model does not outperform a linear fit (ΔAIC criterion), so no knee is supported.
- **RQ3.** Sixteen (executed) and six (imagined) pairs of decision-filter settings have statistically indistinguishable decision accuracy but significantly different false-start rates or SPARC (Bonferroni correction over 351 pairs).
- **Sustained rest (R02).** False starts per minute, executed decoders: raw 5.3, decision filter 4.1, command stage 5.2, both 4.1, learned 3.8; imagined decoders: 6.0, 2.9, 5.7, 3.3, 3.5.
- **Latency.** Cue to first correct decision is approximately 2 s, dominated by the 2 s EEG window; the Butterworth command stage adds approximately 0.3 s; the mapper and the simulated arm add negligible delay.

<p align="center"><img src="docs/figures/fig_rq1.png" alt="RQ1: decoder kappa vs arm motion" width="95%"></p>
<p align="center"><img src="docs/figures/fig_rq2.png" alt="RQ2: effect of each mitigation stage relative to raw output" width="95%"></p>

---

## Limitations

- **Population and setting.** Healthy subjects, offline replay of recorded EEG, simulated arm. No claims are made about patients or physical robots.
- **Offline replica.** The 106-subject experiments use an offline replica of the closed loop. It matched Gazebo on the primary metrics for S001 and S002 (executed) and S002 (imagined). RMS jerk reads approximately 25 % lower in the replica, so jerk and SPARC are treated as secondary, and learned-mitigator latency differs by up to 0.58 s (measured on few trials).
- **5-class decoder.** Per-task 3-class decoders outperform the 5-class decoders used throughout, and most 5-class errors on left/right cues are fists/feet predictions (figure below).
- **Rest condition.** R02 is recorded with eyes closed, whereas the decoders' rest training data are eyes open.
- **Learned mitigator.** The model is trained against the cue and therefore partly re-decodes the EEG; it is reported as a decision-stage method.
- **Simulator dynamics.** In velocity mode the simulated UR3 tracks commands almost exactly (identified lag ≈ 0 ms), so measured and commanded metrics are close.

<p align="center"><img src="docs/figures/fig_5class_vs_3class.png" alt="5-class vs per-task 3-class decoders" width="95%"></p>

<sub>Mean over 106 subjects per bar, 95 % bootstrap CI. A 3-class decoder cannot confuse the two tasks by construction, so panel A partly reflects the additional task decision made by the 5-class decoder. PDF and SVG versions are provided in `docs/figures/`.</sub>

---

## Repository layout

```
config/fwd_vel.yaml          velocity controller definition
src/bci_pipeline/            ROS 2 Python package: nodes, training and evaluation tools
  eeg_common.py              preprocessing shared by training and the live node
  jitter_core.py             filters, reducer, metrics and provenance checks shared by nodes and training
scripts/                     setup, build, launch, run, experiment and analysis scripts
models/                      trained reducer and mitigator parameters (.json); decoders are regenerated
results/                     summary tables, statistics and figures for every experiment
docs/DATA_PROVENANCE.md      code version and provenance of every dataset
docs/REFERENCES.md           cited works (BibTeX in references.bib)
docs/TROUBLESHOOTING.md      known setup issues and their resolution
docs/ROS2_CHEATSHEET.md      ROS 2 command reference for this project
docs/figures/                Figure 1 (PNG, SVG, PPTX) and its generator; paper figures (PNG, SVG, PDF)
```

Not tracked: `data/` (downloaded EEG), `runs*/` (session logs), `bags/`, and the trained decoders (`models/*.joblib`).

---

## Citation

If you use this software, please cite it (see [`CITATION.cff`](CITATION.cff)):

> Gupta, S. (2026). *ur3-sim-jitter-reduction: a testbed for measuring and reducing command jitter in an EEG-driven robotic arm.* GitHub. https://github.com/s0hum/ur3-sim-jitter-reduction

Please also cite the dataset:

> Schalk, G., McFarland, D. J., Hinterberger, T., Birbaumer, N., & Wolpaw, J. R. (2004). BCI2000: a general-purpose brain-computer interface (BCI) system. *IEEE Transactions on Biomedical Engineering*, 51(6), 1034–1043.
>
> Goldberger, A. L., et al. (2000). PhysioBank, PhysioToolkit, and PhysioNet: components of a new research resource for complex physiologic signals. *Circulation*, 101(23), e215–e220.

## Authors

- **Sohum Gupta**: design, implementation, experiments
- **Anirban Chakraborty** (Michigan State University): research mentor

## License

MIT. See [`LICENSE`](LICENSE).
