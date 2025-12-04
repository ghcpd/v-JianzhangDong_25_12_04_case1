#!/usr/bin/env bash
set -euo pipefail

VENV_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/v_jianzhangdong_case1_env"
PYTHON_BIN="${PYTHON:-python}"

if [ ! -d "$VENV_DIR" ]; then
  echo "Creating virtual environment at $VENV_DIR"
  $PYTHON_BIN -m venv "$VENV_DIR"
  source "$VENV_DIR/bin/activate"
  python -m pip install --upgrade pip
  python -m pip install --only-binary=:all: -r requirements.txt
else
  source "$VENV_DIR/bin/activate"
fi

echo "Running tests..."
export PYTHONPATH="$(pwd)${PYTHONPATH:+:${PYTHONPATH}}"
for f in tests/*.py; do
  echo "Executing $f"
  python "$f"
done

echo "All tests completed."
