#!/usr/bin/env bash
# One time: REAL PhysioNet EEGMMIDB data -> CSP+LDA decoder -> trained jitter reducer.
# No synthetic jitter: the reducer is tuned on the decoder's own out-of-fold
# output on real EEG.
#   1. download all 14 runs of the subject (skipped if already present)
#   2. train the 5-class decoder (held-out runs never used for training)
#   3. train the jitter reducer on real out-of-fold decoder output, evaluate on the
#      held-out runs, write models/jitter_reducer_S###.json + results/
# Usage: ./scripts/train_jitter_reducer.sh [subject] [task]
#   task: real (default) | imagined | both
# Extra args for the reducer trainer: TRAIN_ARGS="--w-jerk 0.2" ./scripts/train_jitter_reducer.sh
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
SUBJ="${1:-1}"
TASK="${2:-real}"
S3="$(printf %03d "$SUBJ")"

if ! python3 -c "import numpy, scipy, sklearn, joblib, mne" 2>/dev/null; then
  echo "==> Python EEG packages missing - running setup_eeg.sh first"
  bash "$REPO_DIR/scripts/setup_eeg.sh" "$SUBJ" "$TASK"
fi
python3 -c "import matplotlib" 2>/dev/null || echo "(matplotlib not installed: no figure, tables still written)"

echo "==> Building (registers train_reducer / jitter_reducer)"
cd "$REPO_DIR" && colcon build --symlink-install >/dev/null && source install/setup.bash

echo "==> PhysioNet EEGMMIDB S$S3, all 14 runs -> data/"
ros2 run bci_pipeline download_data --subjects "$SUBJ" --data-dir "$REPO_DIR/data"

echo "==> Decoder (task=$TASK)"
ros2 run bci_pipeline train_decoder --subject "$SUBJ" --task "$TASK" \
  --data-dir "$REPO_DIR/data" --out "$REPO_DIR/models/csp_lda_S$S3.joblib"

echo "==> Jitter reducer"
ros2 run bci_pipeline train_reducer --subject "$SUBJ" \
  --model "$REPO_DIR/models/csp_lda_S$S3.joblib" --data-dir "$REPO_DIR/data" \
  --out "$REPO_DIR/models/jitter_reducer_S$S3.json" --results-dir "$REPO_DIR/results" $TRAIN_ARGS

echo; echo "Done. Next:"
echo "  ./scripts/run_raw.sh               # UR3 + real EEG, no mitigation"
echo "  ./scripts/run_reduced.sh           # same EEG, trained reducer on"
