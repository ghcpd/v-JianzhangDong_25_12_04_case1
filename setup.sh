#!/usr/bin/env bash
set -euo pipefail

# Create a venv outside the project directory
VENV_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/v_jianzhangdong_case1_env"
PYTHON_BIN="${PYTHON:-python}"

$PYTHON_BIN -m venv "$VENV_DIR"
source "$VENV_DIR/bin/activate"

python -m pip install --upgrade pip
python -m pip install --only-binary=:all: -r requirements.txt

echo "Environment created at $VENV_DIR"
