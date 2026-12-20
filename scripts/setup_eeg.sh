#!/usr/bin/env bash
# One-time EEG setup: python deps -> download all 14 PhysioNet runs -> train decoder.
# Usage: ./scripts/setup_eeg.sh [subject] [task]
#   subject: PhysioNet subject number (default 1)
#   task:    real | imagined | both   (default real = executed movements)
set -eo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
SUBJ="${1:-1}"
TASK="${2:-real}"

echo "==> Python packages (numpy, scipy, scikit-learn, joblib, mne)"
# ROS uses the system python3, so install there. apt first (matches the
# system Python exactly); fall back to pip for anything apt doesn't have.
if python3 -c "import numpy, scipy, sklearn, joblib, mne" 2>/dev/null; then
  echo "already installed"
else
  sudo apt update
  sudo apt install -y python3-numpy python3-scipy python3-sklearn python3-joblib || true
  sudo apt install -y python3-mne || true
  if ! python3 -c "import numpy, scipy, sklearn, joblib, mne" 2>/dev/null; then
    echo "apt didn't cover everything -> pip"
    python3 -m pip --version >/dev/null 2>&1 || sudo apt install -y python3-pip
    python3 -m pip install --user --break-system-packages -r "$REPO_DIR/requirements.txt"
  fi
fi
python3 -c "import mne, sklearn; print('mne', mne.__version__, '| scikit-learn', sklearn.__version__)"

echo "==> Rebuilding so the new nodes are registered"
cd "$REPO_DIR" && colcon build --symlink-install && source install/setup.bash

echo "==> Downloading PhysioNet EEGMMIDB subject $SUBJ, all 14 runs (~35 MB) into data/"
ros2 run bci_pipeline download_data --subjects "$SUBJ" --data-dir "$REPO_DIR/data"

echo "==> Training 5-class CSP+LDA (task=$TASK; last run of each task type held out)"
ros2 run bci_pipeline train_decoder --subject "$SUBJ" --task "$TASK" \
  --data-dir "$REPO_DIR/data" --out "$REPO_DIR/models/csp_lda_S$(printf %03d "$SUBJ").joblib"

echo; echo "Done. Next: ./scripts/run_eeg_pipeline.sh full"
