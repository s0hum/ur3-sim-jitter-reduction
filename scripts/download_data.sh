#!/usr/bin/env bash
# Download the PhysioNet EEG Motor Movement/Imagery Database (EEGMMIDB v1.0.0)
# into data/, in the layout every script and node in this repo expects:
#   data/MNE-eegbci-data/files/eegmmidb/1.0.0/S###/S###R##.edf
#
# Does NOT need ROS or a colcon build: only python3 + mne (or, failing that, curl).
# Resumable: files that are already there are skipped, so re-run it after an
# interrupted download.
#
# Usage: ./scripts/download_data.sh                 # all usable subjects (106, ~3.5 GB)
#        ./scripts/download_data.sh 1 2 3           # just these subjects (~35 MB each)
#        DATA_DIR=/some/where ./scripts/download_data.sh
#
# S088, S092 and S100 are always skipped (bad annotations / sampling rate),
# matching EXCLUDED_SUBJECTS in src/bci_pipeline/bci_pipeline/eeg_common.py.
set -eo pipefail
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DATA_DIR="${DATA_DIR:-$REPO_DIR/data}"
EXCLUDED=" 88 92 100 "
URL="https://physionet.org/files/eegmmidb/1.0.0"
OUT="$DATA_DIR/MNE-eegbci-data/files/eegmmidb/1.0.0"

if [ $# -eq 0 ]; then SUBJECTS="$(seq -s ' ' 1 109)"; else SUBJECTS="$*"; fi
KEEP=""
for s in $SUBJECTS; do
  s=$((10#$s))
  if [ "$s" -lt 1 ] || [ "$s" -gt 109 ]; then echo "S$s: no such subject (1-109)" >&2; exit 1; fi
  case "$EXCLUDED" in *" $s "*) echo "skip S$(printf %03d "$s") (known bad recording)";; *) KEEP="$KEEP $s";; esac
done
N=$(echo $KEEP | wc -w)
[ "$N" -gt 0 ] || { echo "nothing to download"; exit 0; }

mkdir -p "$OUT"
FREE_MB=$(df -Pm "$DATA_DIR" | awk 'NR==2{print $4}')
NEED_MB=$((N * 34))
echo "==> EEGMMIDB: $N subjects x 14 runs (~${NEED_MB} MB) -> $OUT"
if [ "$FREE_MB" -lt "$NEED_MB" ]; then
  echo "!! only ${FREE_MB} MB free on $(df -P "$DATA_DIR" | awk 'NR==2{print $6}'); need about ${NEED_MB} MB" >&2
  exit 1
fi

if python3 -c "import mne" 2>/dev/null; then
  # Same code path as `ros2 run bci_pipeline download_data` (MNE checks file hashes).
  echo "==> using mne $(python3 -c 'import mne; print(mne.__version__)')"
  PYTHONPATH="$REPO_DIR/src/bci_pipeline${PYTHONPATH:+:$PYTHONPATH}" \
    python3 -m bci_pipeline.download_data --subjects $KEEP --data-dir "$DATA_DIR" \
    | grep -E '^(S[0-9]{3} R14|skip|Done)' || true
else
  echo "==> mne not installed; downloading with curl (install mne with ./scripts/setup_eeg.sh for hash checks)"
  command -v curl >/dev/null || { echo "need curl or python3-mne" >&2; exit 1; }
  for s in $KEEP; do
    S=$(printf 'S%03d' "$s")
    mkdir -p "$OUT/$S"
    for r in $(seq 1 14); do
      F="${S}R$(printf %02d "$r").edf"
      [ -s "$OUT/$S/$F" ] && continue
      curl -fsSL --retry 5 --retry-delay 3 -o "$OUT/$S/$F.part" "$URL/$S/$F"
      mv "$OUT/$S/$F.part" "$OUT/$S/$F"
    done
    echo "$S done"
  done
fi

echo "==> checking"
MISSING=0
for s in $KEEP; do
  S=$(printf 'S%03d' "$s")
  for r in $(seq 1 14); do
    F="$OUT/$S/${S}R$(printf %02d "$r").edf"
    [ -s "$F" ] || { echo "missing: $F"; MISSING=$((MISSING + 1)); }
  done
done
if [ "$MISSING" -gt 0 ]; then
  echo "!! $MISSING file(s) missing. Re-run the same command to resume." >&2
  exit 1
fi
echo "OK: $N subjects, $((N * 14)) EDF files, $(du -sh "$OUT" | cut -f1) in $OUT"
