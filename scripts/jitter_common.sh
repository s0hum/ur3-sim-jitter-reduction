# shellcheck shell=bash
# Sourced by run_jitter.sh and run_jitter_reduced.sh.
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

SUBJECT="${SUBJECT:-1}"
SEED="${SEED:-0}"
# One place for the stream rates. Every node gets the same numbers, so the
# Nyquist-relative settings (tremor < cmd Nyquist, reducer cutoff = fraction
# of the decision Nyquist) stay consistent if you change them.
DECISION_HZ="${DECISION_HZ:-4}"
CMD_HZ="${CMD_HZ:-50}"
S3="$(printf %03d "$SUBJECT")"
MODEL="$REPO_DIR/models/csp_lda_S${S3}.joblib"
PARAMS="$REPO_DIR/models/jitter_reducer_S${S3}.json"
PIDS=""

check_rates() {
  python3 - "$DECISION_HZ" "$CMD_HZ" "${TREMOR_HZ:-5}" <<'EOF'
import sys
dec, cmd, trem = map(float, sys.argv[1:4])
if abs(40.0 / dec - round(40.0 / dec)) > 1e-9:
    sys.exit(f'DECISION_HZ={dec:g}: eeg_decoder ticks at 40 Hz, so use a divisor of 40 (1, 2, 4, 5, 8, 10)')
if cmd <= dec:
    sys.exit(f'CMD_HZ={cmd:g} must be above DECISION_HZ={dec:g}')
if trem >= cmd / 2:
    sys.exit(f'tremor {trem:g} Hz >= command Nyquist {cmd / 2:g} Hz: it would alias. Raise CMD_HZ above {2 * trem:g}.')
print(f'rates: decisions {dec:g} Hz (Nyquist {dec / 2:g}) | commands {cmd:g} Hz (Nyquist {cmd / 2:g}) '
      f'| tremor {trem:g} Hz < {cmd / 2:g} OK')
EOF
}

ensure_built() {
  if ! ros2 pkg executables bci_pipeline 2>/dev/null | grep -q jitter_reducer; then
    echo "==> New nodes not registered yet - building"
    bash "$REPO_DIR/scripts/build.sh" >/dev/null
    source "$REPO_DIR/install/setup.bash"
  fi
}

ensure_trained() {
  if [ ! -f "$MODEL" ] || [ ! -f "$PARAMS" ]; then
    echo "==> Decoder or trained reducer missing for S${S3} - training now (one time, ~3 min)"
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

# jitter_injector: same params file + same seed in both scripts = identical jitter
start_injector() {
  local out_topic="$1"
  local args=(-p params_file:="$PARAMS" -p "seed:=$SEED" -p "cmd_hz:=$CMD_HZ"
              -p in_topic:=/bci/cmd_clean -p out_topic:="$out_topic")
  [ -n "$SIGMA" ]            && args+=(-p "sigma:=$SIGMA")
  [ -n "$TREMOR_AMP" ]       && args+=(-p "tremor_amp:=$TREMOR_AMP")
  [ -n "$TREMOR_HZ" ]        && args+=(-p "tremor_hz:=$TREMOR_HZ")
  [ -n "$SPURIOUS_PER_MIN" ] && args+=(-p "spurious_per_min:=$SPURIOUS_PER_MIN")
  [ -n "$SPURIOUS_S" ]       && args+=(-p "spurious_s:=$SPURIOUS_S")
  [ -n "$DROP_PROB" ]        && args+=(-p "drop_prob:=$DROP_PROB")
  ros2 run bci_pipeline jitter_injector --ros-args "${args[@]}" &
  PIDS="$PIDS $!"
}

prepare() {
  check_rates
  ensure_built
  ensure_trained
  bash "$REPO_DIR/scripts/ensure_sim.sh"
  trap cleanup INT TERM
}
