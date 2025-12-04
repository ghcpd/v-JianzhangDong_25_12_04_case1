# Dependency maintenance outputs

Overview:
- `requirements.txt`: Updated, secure package pins.
- `requirements_backup.txt`: Backup of original requirements.
- `report.json`: JSON report of packages updated and reasons.
- `Dockerfile`: Minimal image that installs dependencies and runs `auto_test.py`.
- `setup.sh`: Script to install requirements on Linux/macOS.
- `run_test.sh`: Runs `auto_test.py` and writes logs to `logs/test_run.log` (Linux/macOS).
- `run_test.bat`: Windows version to run `auto_test.py` and write logs.
- `auto_test.py`: Creates an external environment, installs dependencies, runs test scripts in `tests/`, writes logs, and appends environment info to this README.

Setup (Linux/macOS):
1. Ensure Python 3.8+ is installed and selected in VSCode.
2. Run:
```
bash setup.sh
```

Setup (Windows):
1. Ensure Python 3.8+ is installed and selected in VSCode.
2. Run in PowerShell:
```
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Running tests (Linux/macOS):
```
bash run_test.sh
```

Running tests (Windows):
```
run_test.bat
```

Using `auto_test.py` directly:
- `auto_test.py` will create a new external virtual environment (outside the project), install dependencies from `requirements.txt`, run all `*.py` files in `tests/` in order, log outputs to `logs/test_run.log`, and append environment info to `README.md`.

Checking logs:
- Test output and summaries are in `logs/test_run.log`.

Environment: C:\Users\V-JIAN~1\AppData\Local\Temp\project-env-xashgfjw\env
Python: Python 3.14.0
Pip: pip 25.2 from C:\Users\V-JIAN~1\AppData\Local\Temp\project-env-xashgfjw\env\Lib\site-packages\pip (python 3.14)

Environment: C:\Users\V-JIAN~1\AppData\Local\Temp\project-env-iyrquc5e\env
Python: Python 3.14.0
Pip: pip 25.2 from C:\Users\V-JIAN~1\AppData\Local\Temp\project-env-iyrquc5e\env\Lib\site-packages\pip (python 3.14)
