#!/usr/bin/env bash
# Phase 6b: repeat the experiment on more PhysioNet subjects with the OFFLINE TWIN
# (arm response = the one fitted from the Gazebo logs; on S001 the twin matched
# Gazebo). No Gazebo needed, ~5 min per subject. Per subject:
#   download -> decoder -> Phase 5 reducer -> block fold decoders -> twin training
#   sessions -> learned mitigator -> twin test sessions (raw / reduced / learned)
# All on real decoder output; no synthetic jitter (pipeline v3).
#   -> evaluate_sim + compare_stages -> results/twin_subjects/S###/
# then summarize_subjects -> results/twin_subjects/summary.{md,json,png}
#
# Twin sessions go to runs_twin/ and twin mitigators to models/twin/, so nothing
# here touches the Gazebo logs in runs/ or the Gazebo-trained models/jitter_mitigator_S001.json.
#
# Usage: ./scripts/run_subjects_twin.sh [subjects... | all]   default: 1 2 3 4 5 6 7 8 9 10
#        all = S001-S109 (S088, S092, S100 are skipped: bad recordings)
# Env:   TASK (executed | imagined, default executed)
#        REDO (0; 1 = redo subjects that already have up-to-date results)
#        RUN_TAG (''; suffix for the output folders)  MODELS_DIR (decoder/reducer folder)
#        ARM_DELAY (0)  ARM_TAU (0.01)
# Resumable: a subject whose results already have the v3.1 metrics is skipped,
# so an interrupted run can just be started again with the same arguments.
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
SUBJECTS="${*:-1 2 3 4 5 6 7 8 9 10}"
[ "$SUBJECTS" = all ] && SUBJECTS="$(seq -s ' ' 1 109)"
TASK="${TASK:-executed}"
ARM=(--arm-delay "${ARM_DELAY:-0}" --arm-tau "${ARM_TAU:-0.01}" --vel-noise 0)
case "$TASK" in
  executed) DEC_TASK=real;     MD="$REPO_DIR/models";          SUF="" ;;
  imagined) DEC_TASK=imagined; MD="$REPO_DIR/models/imagined"; SUF="_imagined" ;;
  *) echo "TASK must be executed or imagined"; exit 1 ;;
esac
# RUN_TAG / MODELS_DIR: send everything to separate folders (used by test_twin_logging.sh)
SUF="$SUF${RUN_TAG:-}"
MD="${MODELS_DIR:-$MD}"
RT="$REPO_DIR/runs_twin$SUF"
MT="$REPO_DIR/models/twin$SUF"
RES="$REPO_DIR/results/twin_subjects$SUF"
mkdir -p "$RT/logs" "$MT" "$RES" "$MD"
LOG="$RT/logs/subjects_$(date +%Y%m%d-%H%M%S).log"
exec > >(tee -a "$LOG") 2>&1
echo "twin subjects [$SUBJECTS] task=$TASK started $(date -Is)  (log: $LOG)"
python3 -c "import mne, sklearn, scipy" || { echo "EEG python packages missing: ./scripts/setup_eeg.sh"; exit 1; }

do_subject() {
  local S="$1"

  local S3; S3="$(printf %03d "$S")"
  OUT="$RES/S$S3"
  if [ "${REDO:-0}" != 1 ] && grep -qs dir_precision "$OUT/sim_stats_S$S3.json"; then
    echo "S$S3: already done with the current metrics, skipping (REDO=1 to redo)"; return 0
  fi
  echo; echo "================ S$S3  $TASK  $(date +%T)"
  mkdir -p "$OUT"
  if [ -d "$RT/sim" ] && ls "$RT/sim" 2>/dev/null | grep -q .; then
    # re-running a subject: drop its old twin sessions so they aren't counted twice
    python3 - "$RT/sim" "$S" <<'EOF'
import json, shutil, sys
from pathlib import Path
for m in Path(sys.argv[1]).glob('*/manifest.json'):
    if int(json.loads(m.read_text()).get('subject', -1)) == int(sys.argv[2]):
        shutil.rmtree(m.parent)
EOF
  fi
  ros2 run bci_pipeline download_data --subjects "$S" --data-dir "$REPO_DIR/data" | tail -1
  MODEL="$MD/csp_lda_S$S3.joblib"
  if [ ! -f "$MODEL" ]; then          # existing decoders (e.g. S001's, used in Gazebo) are kept
    ros2 run bci_pipeline train_decoder --subject "$S" --task "$DEC_TASK" --data-dir "$REPO_DIR/data" \
      --out "$MODEL" | tail -n 4
  fi
  RED="$MD/jitter_reducer_S$S3.json"
  # retrain unless it is real-data AND tuned with the movement limit (v3.1)
  if ! python3 -c "import json,sys; p=json.load(open('$RED')); sys.exit(0 if p.get('jitter_source')=='real_decoder_output' and 'min_move' in json.dumps(p) else 1)" 2>/dev/null; then
    ros2 run bci_pipeline train_reducer --subject "$S" --model "$MODEL" --data-dir "$REPO_DIR/data" \
      --out "$RED" --results-dir "$OUT" | tail -n 9
  fi
  cp "$RED" "$MT/"
  ros2 run bci_pipeline fold_decoders --subject "$S" --model "$MODEL" --data-dir "$REPO_DIR/data" \
    --model-dir "$MD" | tail -1
  ros2 run bci_pipeline sim_twin --subject "$S" --split train --seeds 0 "${ARM[@]}" \
    --data-dir "$REPO_DIR/data" --model-dir "$MD" --runs-dir "$RT" \
    --reducer "$RED" --notes "twin subjects, Gazebo-fitted arm" | tail -1
  ros2 run bci_pipeline train_mitigator --subject "$S" --runs-dir "$RT" --model-dir "$MT" \
    | tail -n 9
  ros2 run bci_pipeline sim_twin --subject "$S" --split test --conditions raw reduced learned \
    --seeds 0 "${ARM[@]}" --data-dir "$REPO_DIR/data" --model-dir "$MD" \
    --runs-dir "$RT" --reducer "$RED" --mitigator "$MT/jitter_mitigator_S$S3.json" | tail -1
  ros2 run bci_pipeline evaluate_sim --subject "$S" --runs-dir "$RT" --model-dir "$MT" \
    --results-dir "$OUT" --source twin | tail -n 14
  ros2 run bci_pipeline compare_stages --subject "$S" --runs-dir "$RT" --model-dir "$MT" \
    --results-dir "$OUT" --source twin | tail -n 22
}

FAILED=""
for S in $SUBJECTS; do
  case "$S" in 88|92|100) echo "skip S$S (bad recording)"; continue;; esac
  # one subject failing (e.g. a decoder near chance) must not stop the others
  set +e
  ( set -eo pipefail; do_subject "$S" )
  rc=$?
  set -e
  if [ $rc -ne 0 ]; then
    echo "!!!!!!!! S$S FAILED (exit $rc) - continuing with the next subject"
    FAILED="$FAILED S$S"
  fi
done
[ -n "$FAILED" ] && echo "failed subjects:$FAILED (see the log above)"

echo; echo "================ summary"
ros2 run bci_pipeline summarize_subjects --results-dir "$RES" --task "$TASK"
echo "finished $(date -Is). Report: $RES/summary.md"
