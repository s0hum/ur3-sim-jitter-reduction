#!/usr/bin/env bash
# Terminal 2: drive the arm from REAL EEG (PhysioNet replay) instead of fake_decoder.
#   eeg_decoder -> jitter_filter -> command_mapper
# left/right fist -> base rotates, both fists -> arm up, both feet -> arm down
# Usage:
#   ./scripts/run_eeg_pipeline.sh [mode] [max_accel] [runs]
#   mode:      none | ema | vote | full   (default full)
#   max_accel: rad/s^2 rate limit in the mapper, 0 = off (default 0.0)
#   runs:      comma list of PhysioNet runs to replay back-to-back
#              (default: the model's held-out test runs, e.g. 11,13 for task=real)
# Env vars: SUBJECT (1), SPEED (1.0 = real time), ALPHA, VOTE_N, THRESHOLD, DWELL_K
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

MODE="${1:-full}"
MAX_ACCEL="${2:-0.0}"
RUNS="${3:-}"
SUBJECT="${SUBJECT:-1}"
MODEL="$REPO_DIR/models/csp_lda_S$(printf %03d "$SUBJECT").joblib"
[ -f "$MODEL" ] || { echo "No model at $MODEL - run ./scripts/setup_eeg.sh first"; exit 1; }

cleanup() {
  echo; echo "Stopping nodes and arm..."
  kill $PIDS 2>/dev/null || true
  wait 2>/dev/null || true
  "$REPO_DIR/scripts/stop_arm.sh" >/dev/null
}
trap cleanup INT TERM

ros2 run bci_pipeline eeg_decoder --ros-args \
  -p subject:=$SUBJECT -p runs:="'$RUNS'" -p speed:=${SPEED:-1.0} \
  -p data_dir:="$REPO_DIR/data" -p model_path:="$MODEL" &
PIDS="$!"
ros2 run bci_pipeline jitter_filter --ros-args \
  -p mode:=$MODE \
  -p alpha:=${ALPHA:-0.3} -p vote_n:=${VOTE_N:-5} \
  -p threshold:=${THRESHOLD:-0.5} -p dwell_k:=${DWELL_K:-3} &
PIDS="$PIDS $!"
ros2 run bci_pipeline command_mapper --ros-args \
  -p max_accel:=$MAX_ACCEL -r /bci/probs:=/bci/probs_filtered &
PIDS="$PIDS $!"

echo "Running REAL EEG: S$SUBJECT runs ${RUNS:-model test runs}  mode=$MODE max_accel=$MAX_ACCEL  (Ctrl+C to stop)"
wait
