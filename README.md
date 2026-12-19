# ur3-sim-jitter-reduction

**A testbed for measuring and reducing command jitter in an EEG-driven robotic arm.**

Real EEG from the PhysioNet Motor Movement/Imagery Database is decoded by a 5-class CSP + LDA classifier and replayed in real time through ROS 2 to drive a simulated UR3 arm in Gazebo. Controlled, seeded jitter (noise, tremor, false activations, dropped commands) is injected into the command stream, and a two-stage reducer trained offline on the same decoder output is evaluated against it on held-out runs. Developed with mentorship from Dr. Anirban Chakraborty, Michigan State University.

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
3. Download the EEG data, train the decoder and the jitter reducer (~3 min, ~35 MB for subject S001):
   ```bash
   ./scripts/train_jitter_reducer.sh     # subject 1, executed movements
   ```
   This writes `models/jitter_reducer_S001.json` (trained parameters) and `results/jitter_reducer_S001.md` + `.png` (held-out comparison).

> **Gazebo opens paused.** After launching the sim, click **▶ (bottom-left)**. Nothing moves until you do.

---

## Using ur3-sim-jitter-reduction

### Run the jitter experiment (real EEG)

Each script starts Gazebo + the velocity controller if they aren't already up, and trains first if needed.

```bash
./scripts/run_jitter.sh                    # UR3 + real EEG + injected jitter, no reduction
./scripts/run_jitter_reduced.sh            # same jitter, trained reducer mitigating it
./scripts/run_jitter_reduced.sh decision   # ablation: decision stage only
./scripts/run_jitter_reduced.sh command    # ablation: command stage only
SEED=3 ./scripts/run_jitter.sh             # another (matched) jitter realisation
TREMOR_AMP=0.1 SPURIOUS_PER_MIN=12 ./scripts/run_jitter.sh   # heavier jitter
./scripts/record.sh jitter_seed0           # second terminal: bag a run for metrics
```

Both runs use the same jitter seed, so the arm receives **identical injected jitter** with and without the reducer. The sim stays up between runs; stop it with `pkill -f "gz sim"` (log in `log/sim.log`).

```
eeg_decoder ─► [jitter_filter] ─► command_mapper ─/bci/cmd_clean─► jitter_injector ─► [jitter_reducer] ─► UR3
 real EEG,        decision stage     50 Hz                          Gaussian, 5 Hz         command stage:
 4 Hz             (trained)                                         tremor, spurious +     gate + low-pass
                                                                    dropped commands       (trained)
```
Brackets = only in the reduced run.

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
| **Jitter injector** | Gaussian noise σ | 0.03 rad/s |
| | tremor | 0.05 rad/s at 5 Hz |
| | spurious commands | 6 /min, 0.25 s each, at 0.3 rad/s |
| | dropped commands | 5 % (controller holds last command) |
| **Command reducer** (trained) | direction gate | 0 s (selected = off) |
| | low-pass | 2nd-order Butterworth, fc = 0.35 × decision Nyquist = 0.70 Hz (Wn = 0.028) |
| **Training** | out-of-fold decoding | 4 contiguous blocks per run, guard gap |
| | search space | α {0.2–1.0}, threshold {0–0.6}, dwell {1–6}, gate {0–0.4 s}, cutoff {0.15–1.0} × 2 Hz |
| | cost | NRMSE + 0.15·log₁₀(jerk ratio) + 0.15·log₁₀(reversal ratio) |
| | constraint | correct-direction time ≥ 0.8 × raw decoder |
| **Evaluation** | conditions | clean reference + 4 jittered conditions × 10 matched seeds |

**Rates and Nyquist.** EEG 160 Hz (Nyquist 80 Hz), decisions 4 Hz (2 Hz), commands 50 Hz (25 Hz). A 4–6 Hz tremor cannot exist in the 4 Hz decision stream (it would alias), so it is injected at the command level. The reducer cutoff is stored as a fraction of the decision Nyquist (`cutoff_frac`) and the Butterworth is designed against the command Nyquist (`Wn = cutoff_frac · (f_dec/2) / (f_cmd/2)`), so the cutoff stays fixed relative to what the decoder can produce if either rate changes. Rates are set with the `DECISION_HZ` and `CMD_HZ` env vars.

**How the reducer is trained** (`train_reducer`): each training run is cut into 4 blocks, and each block is decoded by a CSP + LDA that never saw it (guard gap included), streamed exactly like `eeg_decoder` does. The full chain is then simulated offline with the **same code the nodes run** (`jitter_core.py`), and the decision filter and command reducer are tuned by coordinate search. Held-out runs 11 and 13 are touched only after that, with fresh jitter seeds.

### Held-out results (S001)

| Condition | NRMSE ↓ | RMS jerk ↓ | SPARC ↑ | LDLJ ↑ | Reversals /min ↓ | False starts /min ↓ | Latency (s) ↓ |
|---|---|---|---|---|---|---|---|
| clean (no jitter, no filter) | 0.915 | 150 | −2.94 | −18.0 | 19.7 | 15.1 | 2.24 |
| jittered, no reduction | 0.949 | 310 | −3.20 | −18.8 | 26.1 | 17.6 | 2.19 |
| decision filter only | 0.943 | 298 | −3.24 | −18.8 | 21.0 | 16.2 | 2.35 |
| command reducer only | 0.885 | 1.9 | −2.58 | −10.3 | 15.1 | 15.5 | 2.28 |
| both stages | 0.893 | 1.6 | −2.88 | −10.0 | 13.0 | 12.7 | 2.47 |

Means over 10 seeds; standard deviations and the full table are in [`results/jitter_reducer_S001.md`](results/jitter_reducer_S001.md).

> Metrics are computed on the **commanded joint velocities** (what the controller receives), not on `/joint_states`. Single subject, simulation only: these numbers describe this pipeline on S001, not BCI users in general.

---

## Other ways to run it

**Real EEG without jitter.** Train with `./scripts/setup_eeg.sh` (or `./scripts/setup_eeg.sh 1 imagined` for motor imagery), then, after `launch_sim.sh` + `spawn_controller.sh`:
```bash
./scripts/run_eeg_pipeline.sh none          # raw decoder → arm (baseline)
./scripts/run_eeg_pipeline.sh full          # EMA + threshold + dwell
./scripts/run_eeg_pipeline.sh full 0.5      # + mapper rate limit (rad/s²)
./scripts/run_eeg_pipeline.sh full 0 13     # replay only run 13 (fists/feet)
SPEED=2 ./scripts/run_eeg_pipeline.sh full  # replay 2× faster
```
Split options: `--task real` (default) trains on 3, 5, 7, 9 + baseline 1 and replays 11, 13; `--task imagined` uses 4, 6, 8, 10 → 12, 14; `--task both` uses 3–10 → 11–14. More subjects: `ros2 run bci_pipeline download_data --subjects 1 2 3` or `--all-subjects` (~3.4 GB; exclude S088, S092, S100).

**Scripted fake decoder (no EEG).** Useful for checking the arm and filters. Terminal 1: `./scripts/launch_sim.sh`. Terminal 2:
```bash
./scripts/spawn_controller.sh      # waits for the sim, then loads the velocity controller
./scripts/test_velocity.sh         # optional: base spins 3 s
./scripts/run_pipeline.sh full 0.3 # filter mode, flicker (0–1)
```
Filter modes: `none` (passthrough), `ema` (exponential moving average, `alpha`), `vote` (majority over `vote_n`), `full` (EMA + `threshold` + `dwell_k`). Example: `DWELL_K=5 THRESHOLD=0.6 ./scripts/run_pipeline.sh full 0.4`.

**Nodes by hand.**
```bash
source /opt/ros/lyrical/setup.bash
source ~/ur3-sim-jitter-reduction/install/setup.bash
ros2 run bci_pipeline fake_decoder --ros-args -p flicker:=0.3
ros2 run bci_pipeline jitter_filter --ros-args -p mode:=full
ros2 run bci_pipeline command_mapper --ros-args -r /bci/probs:=/bci/probs_filtered
```

| Node | Does | Key params |
|---|---|---|
| `eeg_decoder` | Replays PhysioNet runs at 160 Hz, publishes `/bci/probs` (5 classes, rest last) and `/bci/true_label` | `subject`, `runs`, `rate_hz`, `speed`, `loop` |
| `fake_decoder` | Scripted left / right / rest with random wrong guesses at 4 Hz | `flicker`, `rate_hz` |
| `jitter_filter` | Decision-stage smoothing of the probabilities | `mode`, `alpha`, `vote_n`, `threshold`, `dwell_k`, `params_file` |
| `command_mapper` | Top class → 6 joint velocities at 50 Hz with soft limits | `speed`, `rate_hz`, `max_accel`, `timeout_s`, `pan_limits`, `lift_limits` |
| `jitter_injector` | Seeded Gaussian / tremor / spurious / dropped jitter on commands | `sigma`, `tremor_amp`, `tremor_hz`, `spurious_per_min`, `spurious_s`, `drop_prob`, `seed` |
| `jitter_reducer` | Command-stage direction gate + Butterworth low-pass | `gate_s`, `cutoff_frac`, `order`, `params_file` |

Messages are `std_msgs/Float32MultiArray` (decoder/filter) and `std_msgs/Float64MultiArray` (6 joint velocities to `/forward_velocity_controller/commands`).

---

## Repo layout

```
config/fwd_vel.yaml              velocity controller definition (see docs/TROUBLESHOOTING.md)
src/bci_pipeline/                ROS 2 Python package (nodes + train_decoder / train_reducer / download_data)
  eeg_common.py                  preprocessing shared by training and the live node
  jitter_core.py                 filter / injector / reducer / metrics shared by nodes and trainer
scripts/                         setup, build, launch, run and record helpers
results/                         held-out comparison table + figure from train_reducer
models/                          trained decoder (.joblib, git-ignored) + reducer params (.json)
docs/figures/                    Figure 1 (PNG, SVG, editable PPTX) + generator script
docs/TROUBLESHOOTING.md          every error hit during setup and the fix
docs/ROS2_CHEATSHEET.md          commands used most often
docs/NEXT_STEPS.md               roadmap
data/  bags/                     downloaded EDFs and recorded bags (git-ignored)
```

---

## Requirements

- Ubuntu with ROS 2 **Lyrical** and Gazebo **Harmonic** (see `scripts/setup.sh`)
- Python packages for the EEG side (`requirements.txt`): numpy, scipy, scikit-learn, mne, joblib, matplotlib (optional, for the results figure)
- ~35 MB disk for subject S001 data; ~3.4 GB for all 109 subjects
- To regenerate Figure 1: python-pptx and `rsvg-convert`

---

## 📄 Citation

If you use this testbed, please cite it (see [`CITATION.cff`](CITATION.cff)):

> Gupta, S. (2026). *ur3-sim-jitter-reduction: a testbed for measuring and reducing command jitter in an EEG-driven robotic arm.* GitHub. https://github.com/s0hum/ur3-sim-jitter-reduction

EEG data: Schalk, G., McFarland, D. J., Hinterberger, T., Birbaumer, N., & Wolpaw, J. R. (2004). BCI2000: a general-purpose brain-computer interface (BCI) system. *IEEE Transactions on Biomedical Engineering*, 51(6), 1034–1043. Distributed via PhysioNet (Goldberger et al., 2000).

---

## Authors

- **Sohum Gupta**: design, implementation, experiments
- **Dr. Anirban Chakraborty** (Michigan State University): research mentor

---

## License

MIT. See [`LICENSE`](LICENSE).
