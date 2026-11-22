# ur3-sim-jitter-reduction

Simulated UR3 arm (ROS 2 Lyrical + Gazebo) driven by a BCI-style command pipeline, used to study **jitter reduction**: how smoothing the decoder's output changes how smoothly the arm moves.

The "brain" is either `fake_decoder` (scripted left / right / rest with adjustable flicker) or `eeg_decoder`, which replays real EEG from PhysioNet EEGMMIDB (executed or imagined left fist / right fist / both fists / both feet) through a trained CSP+LDA classifier. Both publish `/bci/probs` (3 or 5 probabilities, rest always last); the filter and mapper handle either.

## Pipeline

```
fake_decoder ──/bci/probs──► jitter_filter ──/bci/probs_filtered──► command_mapper ──/forward_velocity_controller/commands──► UR3 (Gazebo)
   4 Hz                       none|ema|vote|full                       50 Hz, optional rate limit                               /joint_states
```

| Node | Does | Key params |
|---|---|---|
| `fake_decoder` | Publishes `[p_left, p_right, p_rest]` at 4 Hz from a looping script (rest 3 s, left 5 s, rest 3 s, right 5 s), with random wrong guesses | `flicker` (0–1), `rate_hz` |
| `jitter_filter` | Smooths the probabilities before they reach the mapper | `mode` = `none` / `ema` / `vote` / `full`, `alpha`, `vote_n`, `threshold`, `dwell_k` |
| `command_mapper` | Picks the top class → joint velocity (left/right = base ±, fists/feet = shoulder lift up/down, rest = 0), republished at a steady 50 Hz, with soft joint limits | `speed`, `rate_hz`, `max_accel` (0 = off), `timeout_s`, `pan_limits`, `lift_limits` |

Filter modes:
- `none` — passthrough (baseline)
- `ema` — exponential moving average of probabilities (`alpha`: higher = faster, jumpier)
- `vote` — majority vote over the last `vote_n` decisions
- `full` — EMA + confidence threshold (below `threshold` → rest) + dwell (a class must win `dwell_k` times in a row before the arm switches)

All messages are `std_msgs/Float32MultiArray` (decoder/filter) and `std_msgs/Float64MultiArray` (6 joint velocities to the controller).

## Real EEG (PhysioNet EEGMMIDB)

```
PhysioNet EDF ──► eeg_decoder ──/bci/probs──► jitter_filter ──► command_mapper ──► UR3
 (runs replayed    causal 8–30 Hz + 60 Hz notch,                 left/right → base rotates
  back-to-back     2 s window, 5-class CSP+LDA, 4 Hz             both fists → arm up
  at 160 Hz)       also publishes /bci/true_label                both feet  → arm down
                   (the cue actually given)                      rest       → stop
```

All 14 runs of a subject are downloaded (`data/`, ~35 MB for S001):

| Runs | Task | T1 | T2 |
|---|---|---|---|
| 1, 2 | baseline, eyes open / closed | – (all rest) | |
| 3, 7, 11 | **real** open/close fist | left fist | right fist |
| 4, 8, 12 | **imagined** open/close fist | left fist | right fist |
| 5, 9, 13 | **real** open/close | both fists | both feet |
| 6, 10, 14 | **imagined** open/close | both fists | both feet |

T0 = rest between cues in every task run. The decoder has 5 classes `[left, right, fists, feet, rest]`.

Split (`--task real`, default): train on runs 3, 5, 7, 9 + baseline 1; **replay held-out runs 11 and 13** to drive the arm, so the arm never sees EEG the decoder was trained on. `--task imagined` uses 4, 6, 8, 10 → 12, 14; `--task both` uses 3–10 → 11–14.

**First time only** (installs mne/scikit-learn via apt, downloads all 14 runs, trains into `models/`; `data/` and `models/` are git-ignored):
```bash
./scripts/setup_eeg.sh              # subject 1, executed movements
./scripts/setup_eeg.sh 1 imagined   # or motor imagery
```
Training prints grouped-CV and held-out accuracy plus a 5×5 confusion matrix (chance = 20 %).

**Every session** (after `launch_sim.sh` + `spawn_controller.sh`):
```bash
./scripts/run_eeg_pipeline.sh none          # raw decoder → arm (baseline jitter)
./scripts/run_eeg_pipeline.sh full          # EMA + threshold + dwell
./scripts/run_eeg_pipeline.sh full 0.5      # + mapper rate limit
./scripts/run_eeg_pipeline.sh full 0 13     # replay only run 13 (fists/feet)
SPEED=2 ./scripts/run_eeg_pipeline.sh full  # replay 2× faster
```
The decoder logs truth vs prediction and running accuracy every 10 s. `command_mapper` has soft limits (`pan_limits` ±3.0 rad, `lift_limits` −2.4…−0.8 rad) read from `/joint_states`, so repeated "up"/"down" can't drive the arm into the floor.

Retrain with other settings: `ros2 run bci_pipeline train_decoder --help` (task, runs, window length, CSP components). More subjects: `ros2 run bci_pipeline download_data --subjects 1 2 3` or `--all-subjects` (~3.4 GB).

## Jitter injection + trained jitter reducer (real EEG)

```
eeg_decoder ─► [jitter_filter] ─► command_mapper ─/bci/cmd_clean─► jitter_injector ─► [jitter_reducer] ─► UR3
 real PhysioNet   decision stage     50 Hz                          Gaussian, 4–6 Hz        command stage:
 EEG, 4 Hz        EMA+threshold                                     tremor, spurious +      gate + low-pass
                  +dwell (trained)                                  dropped commands        (trained)
```
Brackets = only in the reduced run. Both runs use the same jitter seed, so the arm gets **identical injected jitter** with and without the reducer.

**One time** (downloads all 14 S001 runs, trains the decoder, then the reducer, ~3 min):
```bash
./scripts/train_jitter_reducer.sh          # subject 1, executed movements
```
Writes `models/jitter_reducer_S001.json` (trained parameters) and `results/jitter_reducer_S001.md` + `.png` (held-out comparison).

**Run** (each script starts Gazebo + the velocity controller if they aren't up, and trains first if needed):
```bash
./scripts/run_jitter.sh                    # UR3 + real EEG + injected jitter, no reduction
./scripts/run_jitter_reduced.sh            # same jitter, trained reducer mitigating it
./scripts/run_jitter_reduced.sh decision   # ablation: decision stage only
./scripts/run_jitter_reduced.sh command    # ablation: command stage only
SEED=3 ./scripts/run_jitter.sh             # another (matched) jitter realisation
TREMOR_AMP=0.1 SPURIOUS_PER_MIN=12 ./scripts/run_jitter.sh   # heavier jitter
./scripts/record.sh jitter_seed0           # terminal 2: bag a run for metrics
```
The sim stays up between runs; stop it with `pkill -f "gz sim"` (log in `log/sim.log`).

**How the reducer is trained** (`train_reducer`): each training run (3, 5, 7, 9, 1) is cut into 4 blocks, and each block is decoded by a CSP+LDA that never saw it (guard gap included), streamed exactly like `eeg_decoder` does. The full chain is then simulated offline with the **same code the nodes run** (`jitter_core.py`), and the decision filter (alpha, threshold, dwell) and command reducer (gate, cutoff) are tuned to minimise tracking error + jerk + direction reversals, while keeping ≥ 80 % of the raw decoder's correct-direction time. Only after that are the held-out runs 11 and 13 touched, with fresh jitter seeds.

**Nyquist / rates.** Three streams, one set of rates (`DECISION_HZ`, `CMD_HZ` env vars; every node gets the same numbers):

| stream | rate | Nyquist | consequence |
|---|---|---|---|
| EEG | 160 Hz | 80 Hz | 8–30 Hz band-pass and 60 Hz notch both below it |
| decisions | 4 Hz | 2 Hz | real intent has nothing above 2 Hz, and a 4–6 Hz tremor can't exist here (it would alias), so it's injected at the command level |
| commands | 50 Hz | 25 Hz | tremor must be < 25 Hz (injector refuses otherwise) |

The reducer cutoff is stored as a **fraction of the decision Nyquist** (`cutoff_frac`) and the Butterworth is designed against the **command Nyquist** (`Wn = cutoff_frac·(f_dec/2)/(f_cmd/2)`), so if either rate changes the cutoff stays the same in Hz relative to what the decoder can produce. The jitter nodes also warn if messages arrive at a rate other than the one they were designed for.

## Repo layout

```
config/fwd_vel.yaml          velocity controller definition (see Troubleshooting for why)
scripts/setup.sh             one-time install + build
scripts/build.sh             rebuild after editing code
scripts/launch_sim.sh        terminal 1: Gazebo + UR3
scripts/spawn_controller.sh  terminal 2: load velocity controller (every sim launch)
scripts/test_velocity.sh     spin base 3 s to confirm control works
scripts/run_pipeline.sh      run fake decoder → filter → mapper
scripts/setup_eeg.sh         one-time: pip deps, download PhysioNet, train decoder
scripts/run_eeg_pipeline.sh  run REAL EEG decoder → filter → mapper
scripts/train_jitter_reducer.sh  one-time: data → decoder → trained jitter reducer
scripts/run_jitter.sh        UR3 + real EEG + injected jitter (no reduction)
scripts/run_jitter_reduced.sh  same jitter + trained reducer (both | decision | command)
scripts/ensure_sim.sh        start Gazebo + controller if not running (used by the two above)
results/                     held-out comparison tables + figure from train_reducer
requirements.txt             python deps for the EEG side
data/  models/               downloaded EDFs and trained decoders (git-ignored)
scripts/record.sh            ros2 bag record a run into bags/
scripts/stop_arm.sh          send zero velocity
src/bci_pipeline/            ROS 2 Python package: fake_decoder, eeg_decoder, jitter_filter,
                             command_mapper, jitter_injector, jitter_reducer,
                             + train_decoder / train_reducer / download_data tools.
                             eeg_common.py = preprocessing shared by training and live node
                             jitter_core.py = filter / injector / reducer / metrics shared by
                             the nodes and the offline trainer (same code both ways)
docs/TROUBLESHOOTING.md      every error hit during setup and the fix
docs/ROS2_CHEATSHEET.md      commands used most often
docs/NEXT_STEPS.md           roadmap
```

## Quick start

Tested on Ubuntu with ROS 2 **Lyrical**.

**First time only:**
```bash
git clone https://github.com/s0hum/ur3-sim-jitter-reduction.git ~/ur3-sim-jitter-reduction
cd ~/ur3-sim-jitter-reduction
./scripts/setup.sh
sudo reboot          # if setup upgraded graphics/system packages
```

**Every session:**

Terminal 1:
```bash
cd ~/ur3-sim-jitter-reduction
./scripts/launch_sim.sh
```
Gazebo opens → **click ▶ (bottom-left)**. Nothing moves until you do.

Terminal 2:
```bash
cd ~/ur3-sim-jitter-reduction
./scripts/spawn_controller.sh      # waits for the sim, then loads the velocity controller
./scripts/test_velocity.sh         # optional: base spins 3 s
./scripts/run_pipeline.sh full 0.3 # mode, flicker
```
Ctrl+C stops the nodes and the arm.

## Comparing filters

```bash
./scripts/run_pipeline.sh none 0.3        # baseline: jerks on every flicker
./scripts/run_pipeline.sh ema  0.3
./scripts/run_pipeline.sh vote 0.3
./scripts/run_pipeline.sh full 0.3
./scripts/run_pipeline.sh none 0.3 0.5    # rate limiter only (max_accel 0.5 rad/s²)
DWELL_K=5 THRESHOLD=0.6 ./scripts/run_pipeline.sh full 0.4
```

Record a run (terminal 3, while the pipeline runs):
```bash
./scripts/record.sh full_flicker03
```
Bags go to `bags/` (git-ignored).

## Running nodes by hand

```bash
source /opt/ros/lyrical/setup.bash
source ~/ur3-sim-jitter-reduction/install/setup.bash
ros2 run bci_pipeline fake_decoder --ros-args -p flicker:=0.3
ros2 run bci_pipeline jitter_filter --ros-args -p mode:=full
ros2 run bci_pipeline command_mapper --ros-args -r /bci/probs:=/bci/probs_filtered
```
`-r /bci/probs:=/bci/probs_filtered` makes the mapper listen to the filter. Drop the filter node and the `-r` to drive the mapper straight from the decoder.

## Project context

Part of an EEG motor-imagery BCI project with Dr. Anirban Chakraborty (MSU): decode imagined movement from EEG, drive a simulated UR3, and measure how much post-decoding smoothing reduces jitter vs. how much delay it adds.
