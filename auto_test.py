#!/usr/bin/env python3
"""
Auto test runner that:
- Detects the active Python interpreter (VS Code-selected or current).
- Always creates a fresh virtual environment in a system temp directory (never inside the project).
- Installs requirements from requirements.txt.
- Executes all test scripts in tests/.
- Logs results to logs/test_run.log.
- Appends environment details to README.md.
"""

from __future__ import annotations

import os
import sys
import subprocess
import tempfile
from pathlib import Path
from datetime import datetime


def detect_base_interpreter() -> Path:
    # If VS Code provides a selected interpreter path via env, prefer it; otherwise use sys.executable
    env_path = os.environ.get("VSCODE_PYTHON_PATH")
    if env_path:
        return Path(env_path).resolve()
    return Path(sys.executable).resolve()


def create_fresh_env(base_python: Path) -> Path:
    env_dir = Path(tempfile.mkdtemp(prefix="auto_test_env_"))
    # Create venv using the base interpreter
    subprocess.run([str(base_python), "-m", "venv", str(env_dir)], check=True)
    return env_dir


def bin_path(env_dir: Path, name: str) -> Path:
    if os.name == "nt":
        return env_dir / "Scripts" / (name + ".exe" if not name.endswith(".exe") else name)
    return env_dir / "bin" / name


def install_requirements(env_dir: Path, repo_root: Path) -> None:
    python_bin = bin_path(env_dir, "python")
    subprocess.run([str(python_bin), "-m", "pip", "install", "--upgrade", "pip"], check=True)
    subprocess.run([
        str(python_bin), "-m", "pip", "install", "--only-binary", ":all:", "-r", str(repo_root / "requirements.txt")
    ], check=True)


def run_tests(env_dir: Path, repo_root: Path, log_path: Path) -> None:
    python_bin = bin_path(env_dir, "python")
    tests_dir = repo_root / "tests"
    tests = sorted(tests_dir.glob("*.py"))
    log_path.parent.mkdir(parents=True, exist_ok=True)

    env = os.environ.copy()
    current_py_path = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = str(repo_root) + (os.pathsep + current_py_path if current_py_path else "")

    with log_path.open("a", encoding="utf-8") as logf:
        logf.write(f"\n===== Test run at {datetime.now().isoformat()} =====\n")
        for test_file in tests:
            logf.write(f"\n--- Running {test_file.name} ---\n")
            result = subprocess.run(
                [str(python_bin), str(test_file)],
                capture_output=True,
                text=True,
                env=env,
                cwd=str(repo_root),
            )
            logf.write(result.stdout)
            logf.write(result.stderr)
            logf.write(f"Return code: {result.returncode}\n")
            logf.flush()
            if result.returncode != 0:
                raise SystemExit(f"Test {test_file.name} failed; see {log_path}")


def append_env_info(env_dir: Path, repo_root: Path) -> None:
    readme = repo_root / "README.md"
    readme_exists = readme.exists()

    python_bin = bin_path(env_dir, "python")
    py_ver = subprocess.check_output([str(python_bin), "--version"], text=True).strip()
    pip_ver = subprocess.check_output([str(python_bin), "-m", "pip", "--version"], text=True).strip()

    entry = (
        f"- {datetime.now().isoformat()} | env: {env_dir.name} | path: {env_dir} | "
        f"{py_ver} | {pip_ver}\n"
    )

    header = "## Auto Test Runs\n"
    with readme.open("a" if readme_exists else "w", encoding="utf-8") as f:
        if not readme_exists:
            f.write("# Project\n\n")
        # Avoid duplicate header insertion if possible
        content_marker = header if readme_exists else ""
        if readme_exists:
            # Check if header already exists; if not, add it
            with readme.open("r", encoding="utf-8") as rf:
                text = rf.read()
            if header not in text:
                f.write("\n" + header)
        else:
            f.write("\n" + header)
        f.write(entry)


def main() -> None:
    repo_root = Path(__file__).resolve().parent
    base_python = detect_base_interpreter()
    print(f"Using base interpreter: {base_python}")

    env_dir = create_fresh_env(base_python)
    print(f"Created fresh env at: {env_dir}")

    install_requirements(env_dir, repo_root)
    print("Requirements installed.")

    log_path = repo_root / "logs" / "test_run.log"
    run_tests(env_dir, repo_root, log_path)
    print(f"Tests succeeded. Log: {log_path}")

    append_env_info(env_dir, repo_root)
    print("Appended environment info to README.md")


if __name__ == "__main__":
    main()
