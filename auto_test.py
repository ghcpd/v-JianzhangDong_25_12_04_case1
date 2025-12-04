#!/usr/bin/env python3
"""
Create an external temporary virtual environment, install dependencies from requirements.txt,
run the tests in tests/ and write logs to logs/test_run.log. Append environment metadata to README.md.

This script never creates a venv inside the project directory and always creates a new external env.
"""
import os
import sys
import subprocess
import shutil
import tempfile
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parent
LOG_DIR = ROOT / 'logs'
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / 'test_run.log'
REQUIREMENTS = ROOT / 'requirements.txt'
TESTS_DIR = ROOT / 'tests'
README = ROOT / 'README.md'


def run(cmd, env=None, capture=False):
    print(f"> Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, stdout=subprocess.PIPE if capture else None, stderr=subprocess.STDOUT, env=env)
    return result


def main():
    timestamp = datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')
    tmp_base = Path(tempfile.gettempdir())
    env_name = f"project_env_{timestamp}"
    env_path = tmp_base / env_name

    # Ensure we never create env inside project folder
    if str(ROOT) in str(env_path):
        raise RuntimeError("Refusing to create venv inside project directory")

    # Create a new environment using current Python interpreter
    print(f"Creating external virtual environment at: {env_path}")
    if env_path.exists():
        shutil.rmtree(env_path)

    # Use the same python interpreter to create the venv to ensure compatibility
    create_cmd = [sys.executable, '-m', 'venv', str(env_path)]
    run(create_cmd)

    # Resolve path to pip and python inside venv
    if os.name == 'nt':
        venv_python = env_path / 'Scripts' / 'python.exe'
        venv_pip = env_path / 'Scripts' / 'pip.exe'
    else:
        venv_python = env_path / 'bin' / 'python'
        venv_pip = env_path / 'bin' / 'pip'

    # Upgrade pip and install requirements
    print('Upgrading pip and installing requirements...')
    res = run([str(venv_python), '-m', 'pip', 'install', '--upgrade', 'pip'], capture=True)
    pip_upgrade_out = res.stdout.decode('utf-8', errors='replace') if res.stdout else ''
    res2 = run([str(venv_python), '-m', 'pip', 'install', '-r', str(REQUIREMENTS)], capture=True)
    pip_install_out = res2.stdout.decode('utf-8', errors='replace') if res2.stdout else ''

    # If pip install failed, include the output in the log and continue so we can diagnose failures
    if res2.returncode != 0:
        print('pip install failed; installation output will be included in the test log.')

    # Run tests: execute each .py file in tests/ with the env's python and capture output
    results = []
    for test_file in sorted(TESTS_DIR.glob('*.py')):
        print(f"Executing test: {test_file.name}")
        env = os.environ.copy()
        # Ensure project root is on PYTHONPATH so tests can import project modules
        env['PYTHONPATH'] = str(ROOT)
        proc = subprocess.run([str(venv_python), str(test_file)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env)
        out = proc.stdout.decode('utf-8', errors='replace')
        results.append({'test': test_file.name, 'returncode': proc.returncode, 'output': out})

    # Write log file
    with open(LOG_FILE, 'a', encoding='utf-8') as fh:
        fh.write(f"\n===== Test run: {timestamp} =====\n")
        fh.write(f"Environment: {env_name}\n")
        fh.write(f"Env path: {env_path}\n")
        fh.write(f"Python: {subprocess.check_output([str(venv_python),'--version']).decode().strip()}\n")
        fh.write(f"Pip: {subprocess.check_output([str(venv_pip),'--version']).decode().strip()}\n")
        for r in results:
            fh.write(f"\n--- {r['test']} (returncode={r['returncode']}) ---\n")
            fh.write(r['output'])

        fh.write('\n=== pip upgrade output ===\n')
        fh.write(pip_upgrade_out + '\n')
        fh.write('\n=== pip install output ===\n')
        fh.write(pip_install_out + '\n')

    # Append environment metadata to README.md
    with open(README, 'a', encoding='utf-8') as fh:
        fh.write(f"\n- Environment created: {env_name}\n")
        fh.write(f"  - Path: {env_path}\n")
        fh.write(f"  - Python: {subprocess.check_output([str(venv_python),'--version']).decode().strip()}\n")
        fh.write(f"  - Pip: {subprocess.check_output([str(venv_pip),'--version']).decode().strip()}\n")

    print(f"Tests complete. Logs written to: {LOG_FILE}")
    print(f"README updated with environment metadata.")


if __name__ == '__main__':
    main()
