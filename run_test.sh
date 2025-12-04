#!/usr/bin/env bash
set -euo pipefail
mkdir -p logs
python auto_test.py | tee logs/test_run.log
