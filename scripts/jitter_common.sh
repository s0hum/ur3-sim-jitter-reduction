# shellcheck shell=bash
# Sourced by run_raw.sh, run_reduced.sh, run_learned.sh and collect_sim_data.sh.
#
# Pipeline v3: NO synthetic jitter. The arm is driven by the real CSP+LDA
# decoder replaying PhysioNet EEGMMIDB EEG; the jitter is the decoder's own
# errors (wrong classes, flicker, false activations during T0 rest).
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

SUBJECT="${SUBJECT:-1}"
# One place for the stream rates. Every node gets the same numbers, so the
# Nyquist-relative settings (reducer cutoff = fraction of the decision
# Nyquist) stay consistent if you change them.
DECISION_HZ="${DECISION_HZ:-4}"
CMD_HZ="${CMD_HZ:-50}"
S3="$(printf %03d "$SUBJECT")"
# MODELS_DIR: where the decoder, reducer, fold decoders and mitigator live.
# Default models/ (executed task). The imagined task uses models/imagined
# (set by run_phase6.sh TASK=imagined); nothing there is trained here.
MODELS_DIR="${MODELS_DIR:-$REPO_DIR/models}"
MODEL="$MODELS_DIR/csp_lda_S${S3}.joblib"
PARAMS="$MODELS_DIR/jitter_reducer_S${S3}.json"
PIDS=""

check_rates() {
  python3 - "$DECISION_HZ" "$CMD_HZ" <<'PY'
import sys
dec, cmd = map(float, sys.argv[1:3])
if abs(40.0 / dec - round(40.0 / dec)) > 1e-9:
    sys.exit(f'DECISION_HZ={dec:g}: eeg_decoder ticks at 40 Hz, so use a divisor of 40 (1, 2, 4, 5, 8, 10)')
if cmd <= dec:
    sys.exit(f'CMD_HZ={cmd:g} must be above DECISION_HZ={dec:g}')
print(f'rates: decisions {dec:g} Hz (Nyquist {dec / 2:g}) | commands {cmd:g} Hz (Nyquist {cmd / 2:g})')
PY
}

# 0 if the trained params file exists AND was trained on real decoder output only
is_real_params() {
  [ -f "$1" ] && python3 - "$1" <<'PY'
import json, sys
p = json.load(open(sys.argv[1]))
inj = p.get('injection') or {}
ok = (p.get('jitter_source') == 'real_decoder_output' and p.get('synthetic_jitter') is False
      and not any(float(v or 0) for k, v in inj.items() if k not in ('seed', 'speed')))
sys.exit(0 if ok else 1)
PY
}

ensure_built() {
  # rebuild when this checkout's nodes aren't registered yet, or the removed
  # synthetic-jitter nodes still are
  local have; have="$(ros2 pkg executables bci_pipeline 2>/dev/null || true)"
  if ! grep -q jitter_reducer <<<"$have" || ! grep -q jitter_mitigator <<<"$have" \
     || ! grep -q sim_logger <<<"$have" || grep -q jitter_injector <<<"$have"; then
    echo "==> Rebuilding bci_pipeline"
    bash "$REPO_DIR/scripts/build.sh" >/dev/null
    source "$REPO_DIR/install/setup.bash"
  fi
}

ensure_trained() {
  if [ "$MODELS_DIR" != "$REPO_DIR/models" ]; then
    if [ ! -f "$MODEL" ] || ! is_real_params "$PARAMS"; then
      echo "ERROR: $MODEL or a real-data $PARAMS is missing. For TASK=imagined run first:"
      echo "  TASK=imagined ./scripts/run_subjects_twin.sh $SUBJECT"
      exit 1
    fi
    return 0
  fi
  if [ ! -f "$MODEL" ] || ! is_real_params "$PARAMS"; then
    [ -f "$PARAMS" ] && echo "==> $PARAMS was trained on SYNTHETIC jitter - retraining on real decoder output"
    echo "==> Training decoder + reducer for S${S3} on PhysioNet EEGMMIDB (one time, ~1 min)"
    bash "$REPO_DIR/scripts/train_jitter_reducer.sh" "$SUBJECT"
  fi
}

cleanup() {
  echo; echo "Stopping nodes and arm..."
  kill $PIDS 2>/dev/null || true
  wait 2>/dev/null || true
  "$REPO_DIR/scripts/stop_arm.sh" >/dev/null
}

# eeg_decoder: replays REAL PhysioNet EEG (default: the decoder's held-out runs)
start_decoder() {
  local runs="$1"
  ros2 run bci_pipeline eeg_decoder --ros-args \
    -p subject:=$SUBJECT -p runs:="'$runs'" -p speed:=${SPEED:-1.0} \
    -p rate_hz:=$DECISION_HZ \
    -p data_dir:="$REPO_DIR/data" -p model_path:="$MODEL" &
  PIDS="$PIDS $!"
}

prepare() {
  check_rates
  ensure_built
  ensure_trained
  bash "$REPO_DIR/scripts/ensure_sim.sh"
  trap cleanup INT TERM
}
