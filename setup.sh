#!/usr/bin/env bash
set -euo pipefail

# Create an external virtual environment in a system cache directory (not inside project)
ENV_ROOT="$HOME/.cache/auto_test_envs"
mkdir -p "$ENV_ROOT"
ENV_DIR=$(mktemp -d "$ENV_ROOT/env.XXXXXX")

echo "Creating external virtual environment at: $ENV_DIR"
python3 -m venv "$ENV_DIR"
source "$ENV_DIR/bin/activate"
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

echo "Environment created in: $ENV_DIR"
echo "To activate: source $ENV_DIR/bin/activate"
