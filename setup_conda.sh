#!/usr/bin/env bash
set -euo pipefail

if ! command -v conda >/dev/null 2>&1 && ! command -v mamba >/dev/null 2>&1; then
  echo "conda or mamba not found on PATH. Install Miniconda/Anaconda or mamba and retry." >&2
  exit 2
fi

ENV_NAME="project-tests-$(date +%s)"
echo "Creating conda environment: $ENV_NAME using environment.yml"

if command -v mamba >/dev/null 2>&1; then
  mamba env create -f environment.yml -n "$ENV_NAME"
else
  conda env create -f environment.yml -n "$ENV_NAME"
fi

echo "To activate the environment: conda activate $ENV_NAME"
echo "To run tests inside the environment: conda run -n $ENV_NAME python auto_test.py"
