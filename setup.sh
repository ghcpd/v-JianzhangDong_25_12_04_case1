#!/usr/bin/env bash
set -euo pipefail

# Cross-platform note: This script is intended for Linux/macOS and will create a new external Python
# virtual environment in the system temporary directory (not inside the project).

echo "Creating external virtual environment and installing requirements (Linux/macOS)"

PY=$(which python3 || which python)
if [ -z "$PY" ]; then
  echo "Python not found on PATH. Install Python 3.8+ and retry." >&2
  exit 2
fi

TMPDIR=$(mktemp -d -t project-env-XXXXXX)
VENV_PATH="$TMPDIR/venv"
echo "Creating venv at: $VENV_PATH"
$PY -m venv "$VENV_PATH"
source "$VENV_PATH/bin/activate"
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt

echo "Environment ready. To use it run: source $VENV_PATH/bin/activate"
echo "Note: This environment is created in a system temp directory (external to the project)."
