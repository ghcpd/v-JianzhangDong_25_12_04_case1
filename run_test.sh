#!/usr/bin/env bash
set -euo pipefail

# Run tests using the active Python environment
mkdir -p logs
LOGFILE=logs/test_run.log
echo "Test run started: $(date -u)" > "$LOGFILE"

for f in tests/*.py; do
  echo "Running $f" | tee -a "$LOGFILE"
  python "$f" 2>&1 | tee -a "$LOGFILE"
done

echo "Test run finished: $(date -u)" | tee -a "$LOGFILE"
