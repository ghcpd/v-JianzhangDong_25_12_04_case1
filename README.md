# v-JianzhangDong_25_12_04_case1

## Overview
- `requirements.txt`: Updated, secure dependency pins (Python ≥ 3.9).
- `requirements_backup.txt`: Original dependency list (for reference).
- `report.json`: Dependency audit (issues, original vs updated versions, reasons).
- `Dockerfile`: Containerized environment to run tests.
- `setup.sh`: Linux/macOS helper to create a venv outside the project and install deps.
- `run_test.sh`: Linux/macOS test runner (uses venv at `$XDG_DATA_HOME` or `$HOME/.local/share`).
- `run_test.bat`: Windows test runner (uses venv at `%USERPROFILE%\.venvs`).
- `auto_test.py`: Always creates a fresh external venv, installs deps, runs tests, logs results, and appends env info to this README.
- `logs/test_run.log`: Test output log (created on demand).

## Prerequisites
- Python 3.9+ and pip
- (Linux) `bash`, `venv` module, and for Docker builds: network access to PyPI

## Setup & Usage (Linux/macOS)
1. Make scripts executable:
   ```bash
   chmod +x setup.sh run_test.sh
   ```
2. Create/update the external venv and install deps:
   ```bash
   ./setup.sh
   ```
3. Run tests:
   ```bash
   ./run_test.sh
   ```

## Setup & Usage (Windows)
1. From PowerShell or CMD, run:
   ```bat
   run_test.bat
   ```
   This creates `%USERPROFILE%\.venvs\v_jianzhangdong_case1_env` if absent, installs deps, and runs all `tests/*.py`.

## Docker
- Build:
  ```bash
  docker build -t dependency-case1 .
  ```
- Run (executes `run_test.sh` by default):
  ```bash
  docker run --rm dependency-case1
  ```

## Auto Test Runner
- Run:
  ```bash
  python auto_test.py
  ```
- Behavior:
  - Detects current (VS Code-selected) interpreter as the base.
  - Creates a **fresh** venv in a system temp directory (never reuses or writes inside the repo).
  - Installs `requirements.txt`.
  - Executes all `tests/*.py`.
  - Writes logs to `logs/test_run.log`.
  - Appends env name/path and Python/pip versions to the **Auto Test Runs** section below.

## Logs
- Check `logs/test_run.log` for consolidated test output.

## Auto Test Runs
- 2025-12-04T10:15:00 | env: base | path: D:\python\python.exe | Python 3.14.0 | pip 25.3
