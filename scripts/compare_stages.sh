#!/usr/bin/env bash
# Phase 6: fair comparison (Butterworth re-tuned on the same Gazebo logs) and
# paired 95% bootstrap CIs over cue trials -> results/sim_stats_S###.{md,json}
# Usage: ./scripts/compare_stages.sh [subject]
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
SUBJ="${1:-${SUBJECT:-1}}"
RUNS_DIR="${RUNS_DIR:-$REPO_DIR/runs}"
mkdir -p "$RUNS_DIR/logs"
LOG="$RUNS_DIR/logs/compare_stages_$(date +%Y%m%d-%H%M%S).log"
ros2 run bci_pipeline compare_stages --subject "$SUBJ" --runs-dir "$RUNS_DIR" \
  --model-dir "${MODELS_DIR:-$REPO_DIR/models}" --results-dir "${RESULTS_DIR:-$REPO_DIR/results}" 2>&1 | tee "$LOG"
echo "console log -> $LOG"
