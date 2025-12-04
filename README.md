# Dependency maintenance — environment & testing helper files ✅

This project received dependency updates and helper automation so you can reproduce a clean test environment across platforms.

## What I changed / files added
- `requirements_backup.txt` — backup of the original pinned dependencies (unchanged).
- `requirements.txt` — updated, pinned dependencies to recent, secure and compatible versions.
- `report.json` — simplified JSON report describing each package updated, the original version and the new version with reasons.
- `Dockerfile` — build a clean Docker image with the updated `requirements.txt` and run the tests inside the container.
- `setup.sh` — create an external temporary virtual environment and install requirements on Linux/macOS (does NOT create a venv inside the project directory).
- `run_test.sh` — installs dependencies (if necessary) and runs all test scripts on Linux/macOS and writes results to `logs/test_run.log`.
- `run_test.bat` — equivalent test-runner for Windows.
- `auto_test.py` — automation script which always creates a new external venv (outside the project), installs dependencies from `requirements.txt`, runs tests in `tests/`, writes logs to `logs/test_run.log`, and appends environment details to this README.

## How this was chosen
I updated packages to stable, modern versions to remove known CVEs and to be compatible with recent Python releases. The source files `app/` and `tests/` use pandas/numpy/matplotlib/lxml etc — the chosen versions maintain compatibility for typical Python 3.8+ and are expected to work well with 3.10/3.11.

---

## Quick start — Linux / macOS

1. Build an environment using the system Python (recommended using VS Code's selected interpreter):

```bash
# Option A: use the helper to create an external environment and install requirements
./setup.sh

# Option B: run tests directly using the active python environment
./run_test.sh
```

2. Check test log:

```bash
less logs/test_run.log
```

### Run inside Docker

```bash
docker build -t project-tests .
docker run --rm project-tests
```

---

## Quick start — Windows

1. From an elevated PowerShell or cmd prompt:

```
.\\run_test.bat
```

2. Check test log: open `logs\test_run.log` with Notepad or any editor.

---

## Automated testing via auto_test.py (recommended for reproducible external envs)

This script will:

- Detect the active Python interpreter (for example the one VS Code is using),
- Always create a fresh external virtual environment in the system temp directory (never inside the project),
- Install packages from `requirements.txt`, run all test scripts in `tests/`, and write the full capture to `logs/test_run.log`,
- Append the environment name, absolute path and the Python/pip versions used to this README so builds are reproducible and auditable.

Run it like this:

```bash
python auto_test.py
```

The script will print progress and leave the created external environment in a system temporary directory so it can be inspected if needed.

Note on Python versions
-----------------------
- Some packages (notably numpy/scipy) may not have prebuilt binary wheels for very new Python releases (for example Python 3.13/3.14 on Windows), which causes pip to attempt building from source and fail if C compilers are not installed. For the most reliable test runs on Windows prefer Python 3.10 or 3.11, or use the Dockerfile or a conda environment which provides prebuilt binaries.

## Reproducible conda environment (recommended on Windows when Python wheels are missing)

If you're on Windows (or have a bleeding-edge interpreter) and pip tries to build large packages from source, use the included `environment.yml` to create a conda environment which installs prebuilt numpy/scipy binaries.

Create and use the conda environment (Linux/macOS):

```bash
./setup_conda.sh
# or create manually: conda env create -f environment.yml -n project-tests
```

Create and use the conda environment (Windows):

```powershell
.\setup_conda.bat
# then activate with: conda activate <env-name>
```

After creating the conda environment you can run tests with:

```bash
conda run -n <env-name> python auto_test.py
```

---

## Notes and good practices

- The project contains `requirements_backup.txt` so you can compare the original pins to the updates.
- The automation avoids creating virtual environments inside the repository to prevent committing environment folders.
- If you want a persistent environment, copy the temp venv path printed by `auto_test.py` to a persistent location and reuse it.

---

If you want me to pin to a different Python target (3.8 / 3.9 / 3.10 / 3.11) or further tighten dependency ranges (e.g., <=, >= bounds), I can update the `requirements.txt` and automation scripts accordingly.
