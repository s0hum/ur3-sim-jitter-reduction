#!/usr/bin/env bash
# Phase 6: score the logged held-out sessions on the arm's measured joint velocity.
#   writes: results/sim_mitigation_S###.{md,json,png}
#   logs:   runs/eval_log.jsonl, console output -> runs/logs/evaluate_sim_<time>.log
# Usage: ./scripts/evaluate_sim.sh [subject]   (SOURCE=twin to score twin sessions;
#        RUNS_DIR / RESULTS_DIR to evaluate a throwaway test folder)
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
SUBJ="${1:-${SUBJECT:-1}}"
RUNS_DIR="${RUNS_DIR:-$REPO_DIR/runs}"
RESULTS_DIR="${RESULTS_DIR:-$REPO_DIR/results}"
mkdir -p "$RUNS_DIR/logs"
LOG="$RUNS_DIR/logs/evaluate_sim_$(date +%Y%m%d-%H%M%S).log"
ARGS=(--subject "$SUBJ" --runs-dir "$RUNS_DIR" --model-dir "${MODELS_DIR:-$REPO_DIR/models}"
      --results-dir "$RESULTS_DIR")
[ -n "${SOURCE:-}" ] && ARGS+=(--source "$SOURCE")
ros2 run bci_pipeline evaluate_sim "${ARGS[@]}" 2>&1 | tee "$LOG"
echo "console log -> $LOG"
