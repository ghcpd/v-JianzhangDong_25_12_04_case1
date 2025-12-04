# Dependency maintenance and test automation

Overview
--------

This repository includes updates to `requirements.txt` to ensure packages are current and secure, plus helper scripts to create reproducible environments and run tests.

Files added
-----------

- `requirements_backup.txt` — snapshot of the original pinned packages before updates.
- `requirements.txt` — updated, secure, and compatible package versions.
- `report.json` — JSON report of each change and reason.
- `Dockerfile` — container recipe to build an isolated environment and run `auto_test.py`.
- `setup.sh` — create an external venv in `$HOME/.cache/auto_test_envs` and install dependencies (Linux/macOS).
- `run_test.sh` — run test scripts in `tests/` and write logs to `logs/test_run.log` (Linux/macOS).
- `run_test.bat` — Windows equivalent to run tests and log output.
- `auto_test.py` — Python script that creates a new external virtual environment, installs dependencies, runs tests, and appends environment metadata to this README.

Quick start
-----------

Linux/macOS:

1. Create an external environment and install dependencies:
   - ./setup.sh
2. Run tests using the current shell (or the environment created by setup.sh):
   - ./run_test.sh

Windows:

1. From PowerShell, create an external environment in your home cache and install requirements:
   - python -m venv $env:USERPROFILE\AppData\Local\Temp\auto_test_env
   - $env:PATH = "$env:USERPROFILE\AppData\Local\Temp\auto_test_env\Scripts;" + $env:PATH
   - python -m pip install -r requirements.txt
2. Run tests with `run_test.bat`:
    - .\run_test.bat
    - or to create a project-local .venv and run tests:
       - Open PowerShell in repo root and run: .\create_venv.ps1
      - To revert `requirements.txt` to the original pinned versions and then create `.venv` and run tests: 
         - Open PowerShell in repo root and run: .\revert_and_create.ps1

Using Docker:

1. docker build -t myproject:latest .
2. docker run --rm myproject:latest

Using `auto_test.py` (automatic):

1. Run `python auto_test.py`. This creates a new external venv under `~/.cache/auto_test_envs`, installs dependencies, runs all scripts in `tests/`, writes logs to `logs/test_run.log`, and appends environment info to this README.

Where to look for logs
----------------------

All test output is appended to `logs/test_run.log`.
