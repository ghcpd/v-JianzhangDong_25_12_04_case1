#!/usr/bin/env bash
set -euo pipefail

# Prefer the currently active Python to run auto_test.py which will create the local
# .venv and run the test suite.
python auto_test.py --local-venv
