# ur3-sim-jitter-reduction

**A testbed for measuring and reducing command jitter in an EEG-driven robotic arm.**

Real EEG from the PhysioNet Motor Movement/Imagery Database (EEGMMIDB) is decoded by a 5-class CSP + LDA classifier and replayed in real time through ROS 2 to drive a simulated UR3 arm in Gazebo. The jitter studied here is the **real decoder's**: wrong classes, flicker between classes, false activations during rest and late onsets. **Nothing synthetic is injected** (pipeline v3, 2026-12-18). Mitigation stages (a two-stage Butterworth reducer and a learned second-stage decoder) are trained on real out-of-fold decoder output and evaluated on held-out runs. Developed with mentorship from Dr. Anirban Chakraborty, Michigan State University. Research plan: [`docs/RESEARCH_PLAN_v3.md`](docs/RESEARCH_PLAN_v3.md).

![Figure 1: methods flowchart](docs/figures/Figure1_methods_flowchart.png)

<sub>Figure 1. Methods overview with all parameters. Editable PowerPoint version: [`docs/figures/Figure1_methods_flowchart.pptx`](docs/figures/Figure1_methods_flowchart.pptx). Regenerate with `python3 docs/figures/make_flowchart.py`.</sub>

---

## Download & install

### Linux (Ubuntu) with ROS 2 Lyrical + Gazebo Harmonic

This is the only tested platform.

1. Clone the repo into your home folder (the scripts expect this path):
   ```bash
   git clone https://github.com/s0hum/ur3-sim-jitter-reduction.git ~/ur3-sim-jitter-reduction
   cd ~/ur3-sim-jitter-reduction
   ```
2. Install ROS 2 packages and build the workspace:
   ```bash
   ./scripts/setup.sh
   sudo reboot          # only if setup upgraded graphics/system packages
   ```
3. Download the EEG data (PhysioNet EEGMMIDB). One command gets every usable subject; it needs only `python3` + `mne` (or `curl`), not ROS:
   ```bash
   ./scripts/download_data.sh            # all 106 usable subjects x 14 runs, ~3.5 GB
   ./scripts/download_data.sh 1 2 3      # or just some subjects, ~35 MB each
   ```
   Files go to `data/MNE-eegbci-data/files/eegmmidb/1.0.0/S###/S###R##.edf`. S088, S092 and S100 are skipped (bad recordings). The script checks free disk space first, skips files you already have (re-run it to resume an interrupted download), and ends by checking that all 14 runs are there for every subject. Set `DATA_DIR=/path` to put the data elsewhere. The per-subject scripts below also download whatever they need, so this step is only required up front for the all-subject runs or offline use.
4. Train the decoder and the jitter reducer on real decoder output (~1 min for subject S001):
   ```bash
   ./scripts/train_jitter_reducer.sh     # subject 1, executed movements
   ```
   This writes `models/jitter_reducer_S001.json` (trained parameters) and `results/jitter_reducer_S001.md` + `.png` (held-out comparison).

> **Gazebo opens paused.** After launching the sim, click **▶ (bottom-left)**. Nothing moves until you do.

---

## Using ur3-sim-jitter-reduction

### Drive the arm from real EEG

Each script starts Gazebo + the velocity controller if they aren't already up, and trains first if needed (or if the trained files are pre-v3, i.e. fit on synthetic jitter).

```bash
./scripts/run_raw.sh                       # UR3 + real EEG, raw decoder output, no mitigation
./scripts/run_reduced.sh                   # same EEG, trained reducer (decision + command stage)
./scripts/run_reduced.sh decision          # ablation: decision stage only
./scripts/run_reduced.sh command           # ablation: command stage only
./scripts/run_learned.sh                   # same EEG, learned mitigator (after run_phase6.sh)
./scripts/watch_decoder.sh                 # second terminal: cue vs decoder vs command vs arm, live
./scripts/record.sh raw_R11                # second terminal: bag a run
```

The replay is deterministic, so every condition sees **identical decoder output**. The sim stays up between runs; stop it with `pkill -f "gz sim"` (log in `log/sim.log`).

```
eeg_decoder ─► [jitter_filter] ─► command_mapper ─/bci/cmd_clean─► [jitter_reducer | jitter_mitigator] ─► UR3
 real EEG,        decision stage     50 Hz, soft limits                command stage (trained)
 4 Hz             (trained)
```
Brackets = only in the reduced / learned runs.

### Method and parameters

All values below are the code defaults or the trained values in `models/jitter_reducer_S001.json`.

| Stage | Parameter | Value |
|---|---|---|
| **Data** | dataset | PhysioNet EEGMMIDB v1.0.0, subject S001, executed movement |
| | channels | 21 of 64 (FC5–FC6, C5–C6, CP5–CP6), 160 Hz |
| | train / test runs | 1, 3, 5, 7, 9 / 11, 13 (held out) |
| **Preprocessing** | band-pass | causal 4th-order Butterworth, 8–30 Hz |
| | notch | 60 Hz IIR, Q = 30 |
| | window / hop | 2 s / 0.25 s (→ 4 Hz decisions) |
| **Decoder** | model | CSP, 8 components (Ledoit–Wolf) + shrinkage LDA |
| | classes | left fist, right fist, both fists, both feet, rest |
| **Decision filter** (trained) | mode | `full`: EMA → confidence threshold → dwell |
| | α / threshold / dwell k | 0.5 / 0.4 / 1 |
| **Command mapper** | speed / rate | 0.3 rad/s / 50 Hz |
| | mapping | left/right → base pan ±, fists/feet → shoulder lift ±, rest → 0 |
| | soft limits | pan ±3.0 rad, lift −2.4 … −0.8 rad |
| **Jitter** | source | the real decoder's output on real EEG; nothing injected (v3) |
| **Command reducer** (trained) | direction gate | 0 s (selected = off) |
| | low-pass | 2nd-order Butterworth, fc = 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028) |
| **Training** | out-of-fold decoding | 4 contiguous blocks per run, guard gap |
| | search space | α {0.2–1.0}, threshold {0–0.6}, dwell {1–6}, gate {0–0.4 s}, cutoff {0.15–1.0} × 2 Hz |
| | cost | NRMSE + 0.15·log₁₀(jerk ratio) + 0.15·log₁₀(reversal ratio) |
| | constraint | correct-direction time ≥ 0.8 × raw decoder |
| **Evaluation** | conditions | raw decoder / decision filter / command reducer / both, on held-out runs 11, 13 |

**Rates and Nyquist.** EEG 160 Hz (Nyquist 80 Hz), decisions 4 Hz (2 Hz), commands 50 Hz (25 Hz). The reducer cutoff is stored as a fraction of the decision Nyquist (`cutoff_frac`) and the Butterworth is designed against the command Nyquist (`Wn = cutoff_frac · (f_dec/2) / (f_cmd/2)`), so the cutoff stays fixed relative to what the decoder can produce if either rate changes. Rates are set with the `DECISION_HZ` and `CMD_HZ` env vars.

**How the reducer is trained** (`train_reducer`): each training run is cut into 4 blocks, and each block is decoded by a CSP + LDA that never saw it (guard gap included), streamed exactly like `eeg_decoder` does. The full chain is then simulated offline with the **same code the nodes run** (`jitter_core.py`), and the decision filter and command reducer are tuned by coordinate search against the raw decoder stream. Held-out runs 11 and 13 are touched only after that.

### All-subject results (106 subjects, offline twin)

`./scripts/run_subjects_twin.sh all` then `python3 scripts/make_paper_figures.py` (add `--task imagined` after a `TASK=imagined` run). Figures in `results/figures/`, numbers in `results/twin_subjects/summary.md`.

<p align="center"><img src="results/figures/fig2_mitigation_tradeoff.png" alt="Change vs raw decoder output per subject" width="85%"></p>
<p align="center"><img src="results/figures/fig3_decoder_vs_motion.png" alt="Decoder quality vs arm motion" width="95%"></p>
<p align="center"><img src="results/figures/fig4_by_decoder_quality.png" alt="Cost of mitigation by decoder quality" width="85%"></p>

### Data collection status (2026-12-20)

Data collection is complete. Every dataset, the commit that made it and its status: [`docs/DATA_PROVENANCE.md`](docs/DATA_PROVENANCE.md).

| What | Script | Results |
|---|---|---|
| Closed loop, 106 subjects x executed / imagined (raw, Butterworth, learned) | `run_subjects_twin.sh` | `results/twin_subjects*/` |
| Gazebo check of the twin (S001, S002, executed) | `run_phase6.sh` | `results/sim_mitigation_S00*.md`, `results/sim_stats_S00*.md` |
| Gazebo check of the twin (S002, imagined) | `TASK=imagined SUBJECT=2 run_phase6.sh` | `results/gazebo_imagined/` |
| RQ1 analysis (across and within subjects) | `rq1_analysis.py`, `rq1_within.py` | `results/rq1/`, `results/rq1_within/` |
| RQ2 paper tables and figure | `rq2_tables.py` | `results/rq2_paper/` |
| RQ2 ablation: decision filter only, command stage only | `run_rq2_twin.sh` | `results/twin_rq2*/` |
| R02 sustained rest (false activations) | `run_r02_twin.sh` | `results/twin_r02*/` |
| RQ3 decision-filter sweep (27 settings) | `rq3_sweep.py` | `results/twin_rq3*/` |
| 5-class vs per-task 3-class decoders | `confound_check.py`, `make_confound_figure.py` | `results/confound_check*/` |
| Per-stage latency (Gazebo) | `stage_latency.py` | `results/latency_gazebo/` |
| Raw EEG spectra (Phase 1) | `psd_figure.py` | `results/psd/` |

The python scripts need the workspace sourced first: `source /opt/ros/lyrical/setup.bash && source install/setup.bash`.

**Gazebo, S001 (v3, measured joint velocity, held-out runs 11 + 13):**

| condition | correct dir % ↑ | dir precision ↑ | false starts/min ↓ | latency s ↓ | NRMSE ↓ | SPARC ↑ |
|---|---|---|---|---|---|---|
| raw decoder output | 16.6 | 0.41 | 12.1 | 2.39 | 0.847 | −2.76 |
| Butterworth + decision filter | 15.2 | 0.42 | 8.9 | 2.65 | 0.806 | −2.73 |
| learned mitigator | 24.5 | 0.54 | 8.4 | 1.39 | 0.777 | −2.06 |

**RQ2, executed task, mean of 106 subjects (offline twin):**

| condition | correct dir % | dir precision | latency s | false starts/min | SPARC |
|---|---|---|---|---|---|
| raw decoder output | 23.1 | 0.42 | 1.47 | 8.8 | −2.80 |
| decision filter only | 21.3 | 0.43 | 1.54 | 7.8 | −2.72 |
| command stage only | 20.3 | 0.43 | 1.69 | 12.1 | −2.35 |
| both stages | 19.0 | 0.43 | 1.75 | 9.8 | −2.27 |
| learned mitigator | 18.2 | 0.44 | 1.49 | 7.7 | −2.21 |

Imagined task and paired statistics: `results/twin_rq2_imagined/summary.md`, `results/twin_rq2/summary.md`.

**R02 sustained rest (false starts/min, mean of 106):** executed decoders raw 5.3, decision filter 4.1, command stage 5.2, both 4.1, learned 3.8; imagined decoders 6.0, 2.9, 5.7, 3.3, 3.5. R02 is eyes closed; the decoders' rest training data is eyes open.

**RQ3:** 16 (executed) and 6 (imagined) pairs of decision-filter settings with indistinguishable decision accuracy but different false starts/min or SPARC (Bonferroni over 351 pairs). `results/twin_rq3*/summary.md`.

**RQ1:** across 212 subject x task points, better decoders (Cohen's kappa) give more correct-direction movement (ρ +0.66) and higher direction precision (ρ +0.79), but latency and smoothness barely change. No knee beats a straight line. Within subjects, a filter setting that raises kappa also raises false starts. `results/rq1/summary.md`, `results/rq1_within/summary.md`.

<p align="center"><img src="docs/figures/fig_rq1.png" alt="RQ1: decoder kappa vs arm motion" width="95%"></p>

<p align="center"><img src="docs/figures/fig_rq2.png" alt="RQ2: effect of each mitigation stage vs raw" width="95%"></p>

**Twin vs Gazebo:** primary metrics matched on S001 and S002 (executed) and S002 (imagined). Imagined S002, Gazebo / twin correct direction: raw 20.4 / 20.6, Butterworth 18.2 / 18.2, learned 17.7 / 18.5 %. Jerk reads about 25 % lower in the twin, and learned latency differs most (up to 0.58 s, few trials). See `docs/DATA_PROVENANCE.md`.

**Latency (Gazebo):** about 2 s from cue to first correct decision (mostly the 2 s EEG window); the Butterworth command stage adds about 0.3 s; mapper and arm add about 0.

**Limitation: 5-class decoder.** Per-task 3-class decoders beat the 5-class decoders used here, and most 5-class errors on left/right cues are calls of fists/feet:

<p align="center"><img src="docs/figures/fig_5class_vs_3class.png" alt="5-class vs per-task 3-class decoders" width="95%"></p>

<sub>Mean of 106 subjects per bar, 95 % bootstrap CI. A 3-class decoder cannot confuse the two tasks by construction, so panel A partly reflects the extra task decision the 5-class decoder must make. PDF and SVG versions in `docs/figures/`.</sub>

### Held-out results (S001, v3: real decoder output only)

| Condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | correct dir % ↑ | Reversals /min ↓ | False starts /min ↓ | Latency (s) ↓ |
|---|---|---|---|---|---|---|---|---|
| raw decoder (no reduction) | 0.915 | 150 | −2.94 | −18.0 | 30.5 | 19.7 | 15.1 | 2.24 |
| decision filter only | 0.909 | 118 | −2.92 | −17.9 | 26.8 | 13.2 | 12.3 | 2.47 |
| command reducer only | 0.888 | 2 | −2.63 | −9.9 | 27.0 | 14.4 | 13.2 | 2.29 |
| both stages | 0.899 | 1 | −3.04 | −9.5 | 23.6 | 11.3 | 10.9 | 2.46 |

Means over runs 11 and 13; full table in `results/jitter_reducer_S001.md` after `./scripts/train_jitter_reducer.sh`.

> Metrics are computed on the **commanded joint velocities** (what the controller receives), not on `/joint_states`. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general. All pre-v3 numbers (injected jitter) are superseded.

---

## Phase 6: learn the mitigation from the simulated arm

Phase 5 tuned a Butterworth reducer offline on commanded velocity. Phase 6 closes the loop: PhysioNet EEG drives the **simulated** UR3 (real decoder output, nothing injected), every stage and `/joint_states` are logged, and a second decoder is trained on those logs to output the intended motion.

```bash
./scripts/run_phase6.sh          # everything below, unattended (~30 min of sim time), log in runs/logs/
```
or step by step:
```bash
./scripts/collect_sim_data.sh train   # training runs 1,3,5,7,9, raw decoder output (~10 min)
./scripts/train_mitigator.sh          # -> models/jitter_mitigator_S001.json (+ ablations)
./scripts/collect_sim_data.sh test    # held-out 11,13 x raw/reduced/learned (~15 min)
./scripts/evaluate_sim.sh             # -> results/sim_mitigation_S001.md (+ .json, .png)
./scripts/compare_stages.sh           # fair re-tuned baseline + trial-level CIs -> results/sim_stats_S001.md
./scripts/run_learned.sh              # watch the learned mitigator drive the arm
./scripts/run_subjects_twin.sh        # S001-S010 through the Gazebo-validated offline twin (~5 min/subject, no Gazebo)
```

```
eeg_decoder ──/bci/probs──────────────────┐
     │                                     ▼
command_mapper ─/bci/cmd_clean─► jitter_mitigator ─► UR3
                                 (learned)
sim_logger records all of it + /joint_states → runs/sim/<session>/
```

| Piece | What it does |
|---|---|
| `fold_decoders` | 4 blocked out-of-fold CSP+LDA per training run, so replayed training runs have realistic decoder errors (`eeg_decoder -p fold_map:=…` switches model at block edges) |
| `sim_logger` | Logs `/bci/probs`, `/bci/true_label`, mapper / controller commands and `/joint_states` with arrival times; stops when the decoder goes quiet; writes `streams.npz` + `manifest.json`, appends `runs/index.csv` |
| `home_arm` | Drives the arm to pan 0, lift −1.57 before each session |
| `train_mitigator` | Identifies the arm's velocity response (delay + first-order lag) from `/joint_states`; replays each session through the node's own feature code; logistic regression on decoder-prob history + mapper-command history → cued class (C and class weights by leave-one-run-out CV); tunes the output stage (soft/hard, threshold, low-pass as a fraction of the decision Nyquist) with `train_reducer`'s cost and constraint, scored through the identified arm |
| `jitter_mitigator` | Runs the trained model live in place of `jitter_reducer` |
| `evaluate_sim` | (A) closed-loop sessions scored on **measured** joint velocity and on commanded velocity; (B) offline replay of the logged raw test sessions through each stage (Butterworth only, learned probs-only / command-only / both) |
| `compare_stages` | Re-tunes the Butterworth stage on the same logs, replays every stage on identical logged decoder output, and gives paired 95 % bootstrap CIs over cue trials |
| `sim_twin` | Offline stand-in that writes the same log format. With the arm response fitted from Gazebo (`--arm-delay 0 --arm-tau 0.01`) it matched the v3 Gazebo runs on S001 and S002 (executed task, each sim training its own mitigator; largest gap learned latency, up to 0.46 s; jerk and SPARC read lower in the twin). Used by `run_subjects_twin.sh` for more subjects. Also runs the RQ2 ablation conditions `decision` and `command`. Never mixed with Gazebo sessions; its reports are labelled |
| `summarize_subjects` | Across-subject table, paired differences (subject = unit), Wilcoxon + bootstrap CI → `results/twin_subjects/summary.md` |

**Old sessions.** Pre-v3 sessions (injected jitter) are skipped by training and evaluation; move `runs/sim/*_jittered_*` out of `runs/sim/` to silence the notice.

**Run log.** `runs/index.csv` (one row per session: condition, run, seed, decoder, duration, decision accuracy, real-time factor, git commit), `runs/collect_log.txt`, `runs/train_log.jsonl`, `runs/eval_log.jsonl`, and full console logs in `runs/logs/`. `runs/sim/` and `runs/logs/` are git-ignored.

---

## Other ways to run it

**Real EEG with hand-set filters (no trained stages).** Train with `./scripts/setup_eeg.sh` (or `./scripts/setup_eeg.sh 1 imagined` for motor imagery), then, after `launch_sim.sh` + `spawn_controller.sh`:
```bash
./scripts/run_eeg_pipeline.sh none          # raw decoder → arm (baseline)
./scripts/run_eeg_pipeline.sh full          # EMA + threshold + dwell
./scripts/run_eeg_pipeline.sh full 0.5      # + mapper rate limit (rad/s²)
./scripts/run_eeg_pipeline.sh full 0 13     # replay only run 13 (fists/feet)
SPEED=2 ./scripts/run_eeg_pipeline.sh full  # replay 2× faster
```
Split options: `--task real` (default) trains on 3, 5, 7, 9 + baseline 1 and replays 11, 13; `--task imagined` uses 4, 6, 8, 10 → 12, 14; `--task both` uses 3–10 → 11–14. More subjects: `./scripts/download_data.sh` (all usable subjects, ~3.5 GB) or `./scripts/download_data.sh 1 2 3`; inside ROS the same thing is `ros2 run bci_pipeline download_data --subjects 1 2 3` or `--all-subjects`.

**Nodes by hand.**
```bash
source /opt/ros/lyrical/setup.bash
source ~/ur3-sim-jitter-reduction/install/setup.bash
ros2 run bci_pipeline eeg_decoder --ros-args -p subject:=1 -p runs:="'11'"
ros2 run bci_pipeline jitter_filter --ros-args -p mode:=full
ros2 run bci_pipeline command_mapper --ros-args -r /bci/probs:=/bci/probs_filtered
```

| Node | Does | Key params |
|---|---|---|
| `eeg_decoder` | Replays PhysioNet runs at 160 Hz, publishes `/bci/probs` (5 classes, rest last) and `/bci/true_label` | `subject`, `runs`, `rate_hz`, `speed`, `loop` |
| `jitter_filter` | Decision-stage smoothing of the probabilities | `mode`, `alpha`, `vote_n`, `threshold`, `dwell_k`, `params_file` |
| `command_mapper` | Top class → 6 joint velocities at 50 Hz with soft limits | `speed`, `rate_hz`, `max_accel`, `timeout_s`, `pan_limits`, `lift_limits`, `mirror_topic` |
| `jitter_reducer` | Command-stage direction gate + Butterworth low-pass | `gate_s`, `cutoff_frac`, `order`, `params_file` |

Messages are `std_msgs/Float32MultiArray` (decoder/filter) and `std_msgs/Float64MultiArray` (6 joint velocities to `/forward_velocity_controller/commands`).

---

## Repo layout

```
config/fwd_vel.yaml              velocity controller definition (see docs/TROUBLESHOOTING.md)
src/bci_pipeline/                ROS 2 Python package (nodes + train_decoder / train_reducer / download_data)
  eeg_common.py                  preprocessing shared by training and the live node
  jitter_core.py                 filter / reducer / metrics / provenance check shared by nodes and trainer
scripts/                         setup, build, launch, run and record helpers (download_data.sh = all EEG data)
results/                         held-out tables + figures (train_reducer, evaluate_sim; results/twin = offline stand-in)
runs/                            Phase 6 session logs (sim/), run index + collect/train/eval logs
models/                          trained decoder (.joblib, git-ignored) + reducer params (.json)
docs/TROUBLESHOOTING.md          every error hit during setup and the fix
docs/ROS2_CHEATSHEET.md          commands used most often
docs/NEXT_STEPS.md               roadmap and open items
docs/RESEARCH_PLAN_v3.md         research plan (real EEGMMIDB jitter only)
docs/DATA_PROVENANCE.md          which data came from which run and code version
docs/figures/                    Figure 1 (PNG, SVG, editable PPTX) + generator script; paper figures
                                 fig_rq1, fig_rq1_within, fig_rq2, fig_5class_vs_3class (PNG, SVG, PDF)
results/rq1*/, results/rq2_paper/  RQ1 and RQ2 analysis (tables, fits, figures)
results/gazebo_imagined/         Gazebo check of the twin on the imagined task (S002)
runs_twin*/                      offline twin sessions (twin_rq2*, twin_r02* for RQ2 / R02; git-ignored)
runs_gazebo_imagined/            Gazebo imagined-task sessions (git-ignored)
data/  bags/                     downloaded EDFs and recorded bags (git-ignored)
```

---

## Requirements

- Ubuntu with ROS 2 **Lyrical** and Gazebo **Harmonic** (see `scripts/setup.sh`)
- Python packages for the EEG side (`requirements.txt`): numpy, scipy, scikit-learn, mne, joblib, matplotlib (optional, for the results figure)
- ~35 MB disk for subject S001 data; ~3.5 GB for all 106 usable subjects (`./scripts/download_data.sh`)
- To regenerate Figure 1: python-pptx and `rsvg-convert`

---

## 📄 Citation

If you use this testbed, please cite it (see [`CITATION.cff`](CITATION.cff)):

> Gupta, S. (2026). *ur3-sim-jitter-reduction: a testbed for measuring and reducing command jitter in an EEG-driven robotic arm.* GitHub. https://github.com/s0hum/ur3-sim-jitter-reduction

EEG data: Schalk, G., McFarland, D. J., Hinterberger, T., Birbaumer, N., & Wolpaw, J. R. (2004). BCI2000: a general-purpose brain-computer interface (BCI) system. *IEEE Transactions on Biomedical Engineering*, 51(6), 1034–1043. Distributed via PhysioNet (Goldberger et al., 2000).

---

## Authors

- **Sohum Gupta**: design, implementation, experiments
- **Anirban Chakraborty** (Michigan State University): research mentor

---

## License

MIT. See [`LICENSE`](LICENSE).
