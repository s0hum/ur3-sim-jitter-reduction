#!/usr/bin/env bash
# Phase 6: train the LEARNED jitter mitigator on logged sim sessions.
#   needs: ./scripts/collect_sim_data.sh train   (logs in runs/sim/)
#   writes: models/jitter_mitigator_S###.json (+ _probsonly / _cmdonly ablations)
#   logs:   runs/train_log.jsonl, console output -> runs/logs/train_mitigator_<time>.log
# Usage: ./scripts/train_mitigator.sh [subject]   extra args: TRAIN_ARGS="--w-jerk 0.2"
# Env: RUNS_DIR (runs/)  MODELS_DIR (models/)
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
SUBJ="${1:-${SUBJECT:-1}}"
RUNS_DIR="${RUNS_DIR:-$REPO_DIR/runs}"
MODELS_DIR="${MODELS_DIR:-$REPO_DIR/models}"
mkdir -p "$RUNS_DIR/logs"
LOG="$RUNS_DIR/logs/train_mitigator_$(date +%Y%m%d-%H%M%S).log"
ros2 run bci_pipeline train_mitigator --subject "$SUBJ" --runs-dir "$RUNS_DIR" \
  --model-dir "$MODELS_DIR" $TRAIN_ARGS 2>&1 | tee "$LOG"
echo "console log -> $LOG"
echo "Next: ./scripts/collect_sim_data.sh test    (then ./scripts/evaluate_sim.sh)"
