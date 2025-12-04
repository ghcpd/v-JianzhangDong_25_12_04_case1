#!/usr/bin/env bash
set -euo pipefail

LOGDIR=logs
mkdir -p "$LOGDIR"
LOGFILE="$LOGDIR/test_run.log"

echo "Starting tests: $(date -u)" | tee -a "$LOGFILE"
echo "Python: $(python -V 2>&1)" | tee -a "$LOGFILE"
echo "pip: $(python -m pip --version 2>&1)" | tee -a "$LOGFILE"

echo "Installing requirements (if necessary)..." | tee -a "$LOGFILE"
python -m pip install --upgrade pip setuptools wheel | tee -a "$LOGFILE"
python -m pip install -r requirements.txt | tee -a "$LOGFILE"

FAIL_COUNT=0
for f in tests/case_*.py; do
  echo "---- Running $f ----" | tee -a "$LOGFILE"
  # Ensure project root is on PYTHONPATH so tests can import `app`
  if PYTHONPATH="$(pwd)" python "$f" >> "$LOGFILE" 2>&1; then
    echo "$f: OK" | tee -a "$LOGFILE"
  else
    echo "$f: FAILED" | tee -a "$LOGFILE"
    FAIL_COUNT=$((FAIL_COUNT+1))
  fi
done

if [ "$FAIL_COUNT" -ne 0 ]; then
  echo "Test run completed with failures: $FAIL_COUNT" | tee -a "$LOGFILE"
  exit 1
fi

echo "All tests completed successfully." | tee -a "$LOGFILE"
