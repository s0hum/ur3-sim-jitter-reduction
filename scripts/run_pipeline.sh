#!/usr/bin/env bash
# Terminal 2: run fake_decoder -> jitter_filter -> command_mapper.
# Usage:
#   ./scripts/run_pipeline.sh [mode] [flicker] [max_accel]
#   mode:      none | ema | vote | full   (default full)
#   flicker:   0.0-1.0 chance each fake decision is wrong (default 0.3)
#   max_accel: rad/s^2 rate limit in the mapper, 0 = off (default 0.0)
# Extra filter params via env vars: ALPHA, VOTE_N, THRESHOLD, DWELL_K
# Ctrl+C stops all three nodes and stops the arm.
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

MODE="${1:-full}"
FLICKER="${2:-0.3}"
MAX_ACCEL="${3:-0.0}"

cleanup() {
  echo; echo "Stopping nodes and arm..."
  kill $PIDS 2>/dev/null || true
  wait 2>/dev/null || true
  "$REPO_DIR/scripts/stop_arm.sh" >/dev/null
}
trap cleanup INT TERM

ros2 run bci_pipeline fake_decoder --ros-args -p flicker:=$FLICKER &
PIDS="$!"
ros2 run bci_pipeline jitter_filter --ros-args \
  -p mode:=$MODE \
  -p alpha:=${ALPHA:-0.3} -p vote_n:=${VOTE_N:-5} \
  -p threshold:=${THRESHOLD:-0.5} -p dwell_k:=${DWELL_K:-3} &
PIDS="$PIDS $!"
ros2 run bci_pipeline command_mapper --ros-args \
  -p max_accel:=$MAX_ACCEL -r /bci/probs:=/bci/probs_filtered &
PIDS="$PIDS $!"

echo "Running: mode=$MODE flicker=$FLICKER max_accel=$MAX_ACCEL  (Ctrl+C to stop)"
wait
