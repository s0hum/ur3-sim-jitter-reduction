#!/usr/bin/env bash
# Phase 6, end to end, unattended (~1 h of sim time with the defaults):
#   1. log training sessions (PhysioNet training runs, out-of-fold decoders,
#      REAL decoder output - no synthetic jitter)
#   2. train the learned mitigator on those logs
#   3. log held-out sessions: raw / Butterworth reducer / learned mitigator
#   4. evaluate on /joint_states -> results/sim_mitigation_S###.md
#   5. fair re-tuned baseline + trial-level CIs -> results/sim_stats_S###.md
# Everything also goes to runs/logs/phase6_<time>.log.
# Env: SUBJECT (1)  TRAIN_SEEDS ("0")  TEST_SEEDS ("0")   (repeats; the replay is deterministic)
#      TASK (executed | imagined). TASK=imagined uses the imagined decoders and reducers in
#      models/imagined (from run_subjects_twin.sh TASK=imagined), logs to runs_gazebo_imagined/,
#      writes the Gazebo mitigator to models/imagined/ and the report to results/gazebo_imagined/,
#      so the executed Gazebo data, models and results are never touched.
set -eo pipefail
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TASK="${TASK:-executed}"
case "$TASK" in
  executed) ;;
  imagined) export MODELS_DIR="$REPO_DIR/models/imagined" RUNS_DIR="$REPO_DIR/runs_gazebo_imagined" \
                   RESULTS_DIR="$REPO_DIR/results/gazebo_imagined" ;;
  *) echo "TASK must be executed or imagined"; exit 1 ;;
esac
LOGS_DIR="${RUNS_DIR:-$REPO_DIR/runs}/logs"
mkdir -p "$LOGS_DIR" "${RESULTS_DIR:-$REPO_DIR/results}"
LOG="$LOGS_DIR/phase6_$(date +%Y%m%d-%H%M%S).log"
exec > >(tee -a "$LOG") 2>&1
echo "Phase 6 started $(date -Is)  task=$TASK  (log: $LOG)"
# the Butterworth baseline must be the real-data one before the test sessions use it
source "$REPO_DIR/scripts/jitter_common.sh"
ensure_built
ensure_trained
SEEDS="${TRAIN_SEEDS:-0}" bash "$REPO_DIR/scripts/collect_sim_data.sh" train
bash "$REPO_DIR/scripts/train_mitigator.sh"
SEEDS="${TEST_SEEDS:-0}" bash "$REPO_DIR/scripts/collect_sim_data.sh" test
bash "$REPO_DIR/scripts/evaluate_sim.sh"
bash "$REPO_DIR/scripts/compare_stages.sh"
echo "Phase 6 finished $(date -Is). Report: ${RESULTS_DIR:-$REPO_DIR/results}/sim_mitigation_S$(printf %03d "${SUBJECT:-1}").md"
