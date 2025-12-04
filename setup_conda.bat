@echo off
setlocal

where conda >nul 2>&1 || where mamba >nul 2>&1 || (
  echo conda or mamba not found on PATH. Install Miniconda/Anaconda or mamba and retry.
  exit /b 2
)

set ENV_NAME=project-tests-%RANDOM%
echo Creating conda environment: %ENV_NAME% using environment.yml

where mamba >nul 2>&1 && (
  mamba env create -f environment.yml -n %ENV_NAME%
) || (
  conda env create -f environment.yml -n %ENV_NAME%
)

echo To activate the environment: conda activate %ENV_NAME%
echo To run tests inside the environment: conda run -n %ENV_NAME% python auto_test.py
