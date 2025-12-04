#!/usr/bin/env python3
"""
auto_test.py

Creates a brand-new external Python virtual environment (outside the project directory),
installs packages from requirements.txt, runs tests in tests/ and writes logs to logs/test_run.log.

This script is designed to be used with VS Code (it will detect and use the currently active
interpreter used by VS Code when available as the base python executable), but it will always
create a new external environment (never reuse an existing interpreter).

Important:
- Does NOT create the venv inside the project directory.
- Writes logs into logs/test_run.log and appends environment details to README.md.
"""
from __future__ import annotations

import os
import sys
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOGDIR = ROOT / "logs"
LOGFILE = LOGDIR / "test_run.log"
REQ_FILE = ROOT / "requirements.txt"


def run(cmd, **kwargs):
    print("RUN:", cmd)
    return subprocess.run(cmd, shell=isinstance(cmd, str), **kwargs)


def main():
    LOGDIR.mkdir(exist_ok=True)

    base_python = sys.executable
    print(f"Base Python interpreter: {base_python}")

    # If the active Python is very new (>=3.13) we prefer creating a conda environment from environment.yml
    # because binary wheels for libraries such as numpy/scipy may not exist and pip will try to compile from source.
    v = sys.version_info
    use_conda = False
    conda_exec = shutil.which("mamba") or shutil.which("conda")
    if (v.major, v.minor) >= (3, 13):
        if conda_exec:
            print(f"Detected Python {v.major}.{v.minor} and found conda family tool '{conda_exec}'. Using conda to create a reproducible environment.")
            use_conda = True
        else:
            print(
                f"Detected Python {v.major}.{v.minor}. No conda/mamba found and many scientific wheels may be unavailable for this interpreter.\n"
                "Recommended: use Python 3.10/3.11, install conda/mamba, or use the project's Dockerfile. Aborting to avoid long source builds."
            )
            sys.exit(4)

    # Always create a new external environment in a system-defined temp directory
    tmpdir = Path(tempfile.mkdtemp(prefix="auto_test_env_"))
    env_dir = tmpdir / "venv"

    print(f"Creating external venv at {env_dir}")
    # Use the base python executable to create a venv in the temp dir
    if not use_conda:
        proc = run([base_python, "-m", "venv", str(env_dir)])
        if proc.returncode != 0:
            print("Failed to create venv", file=sys.stderr)
            sys.exit(2)

    # Construct the path to python inside the new venv
    if os.name == "nt":
        venv_python = env_dir / "Scripts" / "python.exe"
    else:
        venv_python = env_dir / "bin" / "python"

    # Ensure pip is available and upgraded (only for venv path)
    if not use_conda:
        run([str(venv_python), "-m", "pip", "install", "--upgrade", "pip", "setuptools", "wheel"])  # ignore return

    # Install requirements
    if use_conda:
        # Create a unique conda env name and prefer mamba if available
        name = f"auto_test_env_{int(time.time())}"
        pm = shutil.which("mamba") or shutil.which("conda")
        print(f"Creating conda environment '{name}' using {pm} and environment.yml")
        cmd = [pm, "env", "create", "-f", str(ROOT / "environment.yml"), "-n", name]
        ret = subprocess.run(cmd)
        if ret.returncode != 0:
            print("Failed to create conda environment", file=sys.stderr)
            sys.exit(5)

        # helper: wrap future python calls using conda run -n <name> python
        def conda_python(cmd_args, **kwargs):
            return subprocess.run([pm, "run", "-n", name, "python"] + cmd_args, **kwargs)

        # Use conda_python for runs
        venv_python_cmd = [pm, "run", "-n", name, "python"]
        print("Conda environment created — using conda-run for subsequent commands.")
    else:
        if REQ_FILE.exists():
            print("Installing requirements from requirements.txt")
            res = run([str(venv_python), "-m", "pip", "install", "-r", str(REQ_FILE)])
            if res.returncode != 0:
                print("Failed to install requirements", file=sys.stderr)
                sys.exit(3)
        else:
            print("requirements.txt not found, skipping pip install")

    # Run test scripts and capture output
    tests_dir = ROOT / "tests"
    failures = 0

    with LOGFILE.open("a", encoding="utf-8") as fh:
        fh.write(f"\n=== Test run started: {time.asctime()} ===\n")
        # Write environment versions
        if use_conda:
            p = subprocess.run(venv_python_cmd + ["-V"], capture_output=True, text=True)
            fh.write(f"Python: {p.stdout or p.stderr}\n")
            pip_v = subprocess.run(venv_python_cmd + ["-m", "pip", "--version"], capture_output=True, text=True)
            fh.write(f"pip: {pip_v.stdout}\n")
        else:
            p = run([str(venv_python), "-V"], capture_output=True, text=True)
            fh.write(f"Python: {p.stdout or p.stderr}\n")
            pip_v = run([str(venv_python), "-m", "pip", "--version"], capture_output=True, text=True)
            fh.write(f"pip: {pip_v.stdout}\n")

        for f in sorted(tests_dir.glob("case_*.py")):
            fh.write(f"---- Running {f.name} ----\n")
            # Ensure the project root is on PYTHONPATH so tests can import `app`.
            env = os.environ.copy()
            env["PYTHONPATH"] = str(ROOT)
            if use_conda:
                proc = subprocess.run(venv_python_cmd + [str(f)], capture_output=True, text=True, env=env)
            else:
                proc = subprocess.run([str(venv_python), str(f)], capture_output=True, text=True, env=env)
            fh.write(proc.stdout or "")
            fh.write(proc.stderr or "")
            if proc.returncode != 0:
                fh.write(f"{f.name}: FAILED (exit {proc.returncode})\n")
                failures += 1
            else:
                fh.write(f"{f.name}: OK\n")

        fh.write(f"=== Test run completed: failures={failures} ===\n")

    # Append environment info to README.md (env name, path, Python/pip versions)
    readme = ROOT / "README.md"
    env_info = []
    if use_conda:
        env_info.append(f"Environment name: {name} (conda/mamba)")
        env_info.append(f"Conda-run command base: {pm}")
        vpy = subprocess.run(venv_python_cmd + ["-V"], capture_output=True, text=True)
        env_info.append(f"Python: {vpy.stdout.strip() or vpy.stderr.strip()}")
        pipv = subprocess.run(venv_python_cmd + ["-m", "pip", "--version"], capture_output=True, text=True)
        env_info.append(f"pip: {pipv.stdout.strip()}")
    else:
        env_info.append(f"Environment name: {tmpdir.name}")
        env_info.append(f"Absolute path: {env_dir}")
        vpy = run([str(venv_python), "-V"], capture_output=True, text=True)
        env_info.append(f"Python: {vpy.stdout.strip() or vpy.stderr.strip()}")
        pipv = run([str(venv_python), "-m", "pip", "--version"], capture_output=True, text=True)
        env_info.append(f"pip: {pipv.stdout.strip()}")

    to_append = "\n" + "\n".join(env_info) + "\n"
    with readme.open("a", encoding="utf-8") if readme.exists() else open(readme, "w", encoding="utf-8") as fh:
        fh.write("\n# Auto-test environment\n")
        fh.write(to_append)

    if failures:
        print(f"Tests finished with {failures} failures. See {LOGFILE} for details.")
        sys.exit(1)

    print(f"All tests passed. See {LOGFILE} for details.")


if __name__ == "__main__":
    main()
