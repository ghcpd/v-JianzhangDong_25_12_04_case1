"""Run all tests in tests/ with current interpreter and append results to logs/test_run.log.
Sets PYTHONPATH to repo root for module imports.
"""
from __future__ import annotations

import datetime as dt
import os
import subprocess
import sys
from pathlib import Path

repo_root = Path(__file__).resolve().parent.parent
log_path = repo_root / "logs" / "test_run.log"
log_path.parent.mkdir(parents=True, exist_ok=True)

env = os.environ.copy()
# Prepend repo root to PYTHONPATH
current_py_path = env.get("PYTHONPATH", "")
env["PYTHONPATH"] = str(repo_root) + (os.pathsep + current_py_path if current_py_path else "")

tests = sorted((repo_root / "tests").glob("*.py"))

with log_path.open("a", encoding="utf-8") as logf:
    logf.write(f"\n===== Test run at {dt.datetime.now().isoformat()} =====\n\n")
    for test in tests:
        logf.write(f"--- Running {test.name} ---\n")
        result = subprocess.run(
            [sys.executable, str(test)],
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
            sys.exit(result.returncode)
