# Project Environment & Test Runner

## Overview ✅
This repository includes updated dependency pins, automated environment creation and test runners for Linux/macOS/Windows, and a Dockerfile for reproducible builds.

Files added/modified:
- `requirements_backup.txt` — original requirements file saved for reference.
- `requirements.txt` — updated and pinned secure dependency versions.
- `report.json` — report of packages updated, reasons and recommended versions.
- `Dockerfile` — image to run tests (based on python:3.11-slim).
- `setup.sh` — installs project dependencies (Linux/macOS).
- `run_test.sh` — wrapper to run `auto_test.py` (Linux/macOS).
- `run_test.bat` — wrapper to run `auto_test.py` (Windows).
- `auto_test.py` — creates an external venv in a system temp location, installs dependencies, runs tests in `tests/`, writes `logs/test_run.log`, and appends environment details to this README.
- `logs/test_run.log` — runtime test logs (created by `auto_test.py`).

---

## Quick start — Linux / macOS ⚙️

1. Ensure Python 3.8+ is installed and accessible as `python`.
2. Update pip if you like: `python -m pip install --upgrade pip`.
3. Install dependencies system-wide (optional):
   - `bash setup.sh`
4. Run tests with auto environment creation:
   - `bash run_test.sh`

## Quick start — Windows 🪟

1. Ensure Python 3.8+ is installed and accessible as `python`.
2. From PowerShell or CMD run:
   - `python -m pip install --upgrade pip`
   - `run_test.bat`

## Docker

Build and run tests inside Docker:

```
docker build -t project-test:latest .
docker run --rm project-test:latest
```

---

## Using `auto_test.py` (what it does) 💡
- Creates a new virtual environment outside the project directory (system temp dir).
- Always creates a new environment (unique name with timestamp).
- Installs packages from `requirements.txt` inside the new env.
- Runs each Python file in `tests/` using that env's Python interpreter.
- Writes test outputs and metadata to `logs/test_run.log` and appends environment details to `README.md`.

---

## Logs

All test runs append output to `logs/test_run.log`.

---

If you need other Python versions or alternate placement for environments, adjust `auto_test.py`.

- Environment created: project_env_20251204T061529Z
  - Path: C:\Users\V-JIAN~1\AppData\Local\Temp\project_env_20251204T061529Z
  - Python: Python 3.14.0
  - Pip: pip 25.2 from C:\Users\v-jiandong\AppData\Local\Temp\project_env_20251204T061529Z\Lib\site-packages\pip (python 3.14)

- Environment created: project_env_20251204T061617Z
  - Path: C:\Users\V-JIAN~1\AppData\Local\Temp\project_env_20251204T061617Z
  - Python: Python 3.14.0
  - Pip: pip 25.2 from C:\Users\v-jiandong\AppData\Local\Temp\project_env_20251204T061617Z\Lib\site-packages\pip (python 3.14)

- Environment created: project_env_20251204T061756Z
  - Path: C:\Users\V-JIAN~1\AppData\Local\Temp\project_env_20251204T061756Z
  - Python: Python 3.14.0
  - Pip: pip 25.3 from C:\Users\V-JIAN~1\AppData\Local\Temp\project_env_20251204T061756Z\Lib\site-packages\pip (python 3.14)

- Environment created: project_env_20251204T061829Z
  - Path: C:\Users\V-JIAN~1\AppData\Local\Temp\project_env_20251204T061829Z
  - Python: Python 3.14.0
  - Pip: pip 25.3 from C:\Users\V-JIAN~1\AppData\Local\Temp\project_env_20251204T061829Z\Lib\site-packages\pip (python 3.14)
