#!/usr/bin/env bash
# R02 sustained-rest test: replay each subject's R02 (eyes-closed baseline, ~1 min,
# all rest) through the offline twin under every condition, to measure false
# activations during continuous rest. R02 is never used in training (decoders train
# on R01 + task runs), so it is a held-out rest run. Nothing is retrained.
# Sessions go to runs_twin_r02{,_imagined}/; results to results/twin_r02{,_imagined}/.
#
# Usage: ./scripts/run_r02_twin.sh [subjects... | all]   default: 1
# Env:   TASK (executed | imagined, default executed)   REDO (0; 1 = redo done subjects)
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
SUBJECTS="${*:-1}"
[ "$SUBJECTS" = all ] && SUBJECTS="$(seq -s ' ' 1 109)"
TASK="${TASK:-executed}"
case "$TASK" in
  executed) MD="$REPO_DIR/models";          MT="$REPO_DIR/models/twin";          SUF="" ;;
  imagined) MD="$REPO_DIR/models/imagined"; MT="$REPO_DIR/models/twin_imagined"; SUF="_imagined" ;;
  *) echo "TASK must be executed or imagined"; exit 1 ;;
esac
RT="$REPO_DIR/runs_twin_r02$SUF"
mkdir -p "$RT/logs" "$RT/sim"
LOG="$RT/logs/r02_$(date +%Y%m%d-%H%M%S).log"
exec > >(tee -a "$LOG") 2>&1
echo "R02 rest test [$SUBJECTS] task=$TASK git $(git -C "$REPO_DIR" rev-parse --short HEAD) started $(date -Is)"
[ -z "$(git -C "$REPO_DIR" status --porcelain --untracked-files=no)" ] || \
  echo "WARNING: uncommitted code changes; sessions will be tagged +dirty"
CONDS="raw decision command reduced learned"

count_done() {
  python3 - "$RT/sim" "$1" <<'EOF'
import json, sys
from pathlib import Path
n = sum(1 for m in Path(sys.argv[1]).glob('*/manifest.json')
        if int(json.loads(m.read_text()).get('subject', -1)) == int(sys.argv[2])
        and (m.parent / 'streams.npz').exists())
print(n)
EOF
}

FAILED=""
for S in $SUBJECTS; do
  case "$S" in 88|92|100) continue;; esac
  S3="$(printf %03d "$S")"
  MIT="$MT/jitter_mitigator_S$S3.json"
  if [ ! -f "$MD/csp_lda_S$S3.joblib" ] || [ ! -f "$MD/jitter_reducer_S$S3.json" ] || [ ! -f "$MIT" ]; then
    echo "S$S3: decoder / reducer / mitigator missing, skipping"; FAILED="$FAILED S$S3"; continue
  fi
  if [ "${REDO:-0}" != 1 ] && [ "$(count_done "$S")" -ge 5 ]; then
    echo "S$S3: done, skipping"; continue
  fi
  python3 - "$RT/sim" "$S" <<'EOF'
import json, shutil, sys
from pathlib import Path
for m in Path(sys.argv[1]).glob('*/manifest.json'):
    if int(json.loads(m.read_text()).get('subject', -1)) == int(sys.argv[2]):
        shutil.rmtree(m.parent)
EOF
  echo "================ S$S3  $TASK  $(date +%T)"
  set +e
  ros2 run bci_pipeline download_data --subjects "$S" --data-dir "$REPO_DIR/data" | tail -1
  ros2 run bci_pipeline sim_twin --subject "$S" --split test --runs 2 --conditions $CONDS \
    --seeds 0 --arm-delay 0 --arm-tau 0.01 --vel-noise 0 \
    --data-dir "$REPO_DIR/data" --model-dir "$MD" --runs-dir "$RT" \
    --reducer "$MD/jitter_reducer_S$S3.json" --mitigator "$MIT" \
    --notes "R02 sustained rest, twin, Gazebo-fitted arm"
  rc=$?
  set -e
  [ $rc -ne 0 ] && { echo "!!!!!!!! S$S3 FAILED (exit $rc)"; FAILED="$FAILED S$S3"; }
done
[ -n "$FAILED" ] && echo "failed / skipped:$FAILED"

echo; echo "================ summary"
if [ "$SUBJECTS" = "$(seq -s ' ' 1 109)" ]; then SUBJ_ARG=(); else SUBJ_ARG=(--subjects $SUBJECTS); fi
python3 "$REPO_DIR/scripts/summarize_r02.py" --task "$TASK" --repo "$REPO_DIR" "${SUBJ_ARG[@]}"
echo "finished $(date -Is). Log: $LOG"
