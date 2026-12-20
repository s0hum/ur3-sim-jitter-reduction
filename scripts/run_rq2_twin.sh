#!/usr/bin/env bash
# RQ2 ablation: replay each subject's held-out test runs through the offline twin
# with ONE mitigation stage at a time (decision filter only, command stage only).
# Uses the decoders and Phase 5 reducers that run_subjects_twin.sh already trained;
# nothing is retrained. Raw / both / learned come from the existing runs_twin*/.
# New sessions go to runs_twin_rq2{,_imagined}/ so the existing twin data is untouched.
#
# Usage: ./scripts/run_rq2_twin.sh [subjects... | all]   default: 1
# Env:   TASK (executed | imagined, default executed)   REDO (0; 1 = redo done subjects)
# Resumable: a subject that already has its 4 sessions is skipped.
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
SUBJECTS="${*:-1}"
[ "$SUBJECTS" = all ] && SUBJECTS="$(seq -s ' ' 1 109)"
TASK="${TASK:-executed}"
case "$TASK" in
  executed) MD="$REPO_DIR/models";          SUF="" ;;
  imagined) MD="$REPO_DIR/models/imagined"; SUF="_imagined" ;;
  *) echo "TASK must be executed or imagined"; exit 1 ;;
esac
RT="$REPO_DIR/runs_twin_rq2$SUF"
mkdir -p "$RT/logs" "$RT/sim"
LOG="$RT/logs/rq2_$(date +%Y%m%d-%H%M%S).log"
exec > >(tee -a "$LOG") 2>&1
echo "RQ2 twin ablation [$SUBJECTS] task=$TASK git $(git -C "$REPO_DIR" rev-parse --short HEAD) started $(date -Is)"
[ -z "$(git -C "$REPO_DIR" status --porcelain --untracked-files=no)" ] || \
  echo "WARNING: uncommitted code changes; sessions will be tagged +dirty"

count_done() {   # sessions already logged for subject $1
  python3 - "$RT/sim" "$1" <<'EOF'
import json, sys
from pathlib import Path
n = 0
for m in Path(sys.argv[1]).glob('*/manifest.json'):
    j = json.loads(m.read_text())
    if int(j.get('subject', -1)) == int(sys.argv[2]) and j.get('condition') in ('decision', 'command') \
            and (m.parent / 'streams.npz').exists():
        n += 1
print(n)
EOF
}

FAILED=""
for S in $SUBJECTS; do
  case "$S" in 88|92|100) continue;; esac
  S3="$(printf %03d "$S")"
  if [ ! -f "$MD/csp_lda_S$S3.joblib" ] || [ ! -f "$MD/jitter_reducer_S$S3.json" ]; then
    echo "S$S3: no decoder/reducer in $MD (run run_subjects_twin.sh first), skipping"
    FAILED="$FAILED S$S3"; continue
  fi
  if [ "${REDO:-0}" != 1 ] && [ "$(count_done "$S")" -ge 4 ]; then
    echo "S$S3: done, skipping"; continue
  fi
  # drop partial / old RQ2 sessions for this subject so nothing is counted twice
  python3 - "$RT/sim" "$S" <<'EOF'
import json, shutil, sys
from pathlib import Path
for m in Path(sys.argv[1]).glob('*/manifest.json'):
    if int(json.loads(m.read_text()).get('subject', -1)) == int(sys.argv[2]):
        shutil.rmtree(m.parent)
EOF
  echo "================ S$S3  $TASK  $(date +%T)"
  set +e
  ros2 run bci_pipeline sim_twin --subject "$S" --split test --conditions decision command \
    --seeds 0 --arm-delay 0 --arm-tau 0.01 --vel-noise 0 \
    --data-dir "$REPO_DIR/data" --model-dir "$MD" --runs-dir "$RT" \
    --reducer "$MD/jitter_reducer_S$S3.json" --notes "RQ2 ablation, twin, Gazebo-fitted arm"
  rc=$?
  set -e
  [ $rc -ne 0 ] && { echo "!!!!!!!! S$S3 FAILED (exit $rc)"; FAILED="$FAILED S$S3"; }
done
[ -n "$FAILED" ] && echo "failed / skipped:$FAILED"

echo; echo "================ summary"
if [ "$SUBJECTS" = "$(seq -s ' ' 1 109)" ]; then SUBJ_ARG=(); else SUBJ_ARG=(--subjects $SUBJECTS); fi
python3 "$REPO_DIR/scripts/summarize_rq2.py" --task "$TASK" --repo "$REPO_DIR" "${SUBJ_ARG[@]}"
echo "finished $(date -Is). Log: $LOG"
