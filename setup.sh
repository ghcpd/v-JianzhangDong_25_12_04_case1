#!/usr/bin/env bash
set -euo pipefail

# Install system prerequisites if needed (left minimal for portability)
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt

echo "Environment setup complete. Use ./run_test.sh to run tests or python auto_test.py to create an external environment and run tests."
