#!/usr/bin/env bash
set -euo pipefail
python -V
python -m pip install --upgrade pip
pip install --upgrade -r requirements.txt
echo "Setup complete."
