#!/usr/bin/env bash
# Self-test before the long all-subject run: is everything being logged correctly?
#
# Runs run_subjects_twin.sh on S001 and S002 (already downloaded, ~6 min) into
# SEPARATE scratch folders (runs_twin_selftest/, models/selftest/,
# models/twin_selftest/, results/twin_subjects_selftest/), so your real results
# are not touched. Then:
#   1. check_twin_logs.py checks every session, run log, model and result file
#   2. runs the script again to check that finished subjects are skipped
#      (that's what makes the 6-hour run resumable)
#   3. deletes the scratch folders (KEEP=1 keeps them)
#
# Usage: ./scripts/test_twin_logging.sh          Env: KEEP (0)  TASK (executed)
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
TAG=_selftest
TASK="${TASK:-executed}"
[ "$TASK" = imagined ] && SUF=_imagined || SUF=""
RT="$REPO_DIR/runs_twin$SUF$TAG"
MD="$REPO_DIR/models/selftest$SUF"
MT="$REPO_DIR/models/twin$SUF$TAG"
RES="$REPO_DIR/results/twin_subjects$SUF$TAG"
rm -rf "$RT" "$MD" "$MT" "$RES"
cleanup() {
  if [ "${KEEP:-0}" = 1 ]; then echo "kept: $RT $MD $MT $RES"
  else rm -rf "$RT" "$MD" "$MT" "$RES"; echo "scratch folders removed (KEEP=1 to keep them)"; fi
}
trap cleanup EXIT

echo "==> [1/3] two-subject run into scratch folders (~6 min)"
RUN_TAG=$TAG MODELS_DIR="$MD" TASK=$TASK bash "$REPO_DIR/scripts/run_subjects_twin.sh" 1 2 \
  > "$REPO_DIR/selftest_run.log" 2>&1 || { echo "run failed - see selftest_run.log"; tail -n 30 "$REPO_DIR/selftest_run.log"; exit 1; }
grep -q "FAILED" "$REPO_DIR/selftest_run.log" && { echo "a subject failed - see selftest_run.log"; grep -B5 FAILED "$REPO_DIR/selftest_run.log"; exit 1; }

echo "==> [2/3] checking sessions, logs, models and results"
python3 "$REPO_DIR/scripts/check_twin_logs.py" "$RT" "$MD" "$MT" "$RES" 1 2

echo "==> [3/3] resume check: running again should skip both subjects"
n_before=$(ls "$RT/sim" | wc -l)
RUN_TAG=$TAG MODELS_DIR="$MD" TASK=$TASK bash "$REPO_DIR/scripts/run_subjects_twin.sh" 1 2 \
  > "$REPO_DIR/selftest_resume.log" 2>&1
n_after=$(ls "$RT/sim" | wc -l)
skipped=$(grep -c "already done" "$REPO_DIR/selftest_resume.log" || true)
if [ "$skipped" = 2 ] && [ "$n_before" = "$n_after" ]; then
  echo "resume OK: both subjects skipped, no new sessions"
else
  echo "RESUME PROBLEM: skipped $skipped/2, sessions $n_before -> $n_after (see selftest_resume.log)"; exit 1
fi
rm -f "$REPO_DIR/selftest_run.log" "$REPO_DIR/selftest_resume.log"
echo; echo "SELF-TEST PASSED - safe to start: nohup ./scripts/run_subjects_twin.sh all > runs_twin/all.out 2>&1 &"
