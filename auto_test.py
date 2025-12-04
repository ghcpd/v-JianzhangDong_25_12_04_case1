#!/usr/bin/env python3
"""
Create a new external Python environment (outside project), install requirements, run tests, and log results.
This script never creates venv inside the project directory and always creates a new environment.
"""
import os
import sys
import subprocess
import tempfile
import shutil
from datetime import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
ENV_CACHE = os.path.expanduser(os.path.join('~', '.cache', 'auto_test_envs'))
os.makedirs(ENV_CACHE, exist_ok=True)

def make_env(base_python=None):
    env_dir = tempfile.mkdtemp(prefix='env.', dir=ENV_CACHE)
    python_exe = base_python or sys.executable
    print(f"Creating env in: {env_dir} using base python: {python_exe}")
    subprocess.check_call([python_exe, '-m', 'venv', env_dir])
    return env_dir

def get_env_python(env_dir):
    if os.name == 'nt':
        return os.path.join(env_dir, 'Scripts', 'python.exe')
    else:
        return os.path.join(env_dir, 'bin', 'python')

def install_requirements(env_python):
    subprocess.check_call([env_python, '-m', 'pip', 'install', '--upgrade', 'pip', 'setuptools', 'wheel'])
    subprocess.check_call([env_python, '-m', 'pip', 'install', '-r', os.path.join(ROOT, 'requirements.txt')])

def run_tests(env_python, logpath):
    os.makedirs(os.path.dirname(logpath), exist_ok=True)
    with open(logpath, 'a', encoding='utf-8') as logf:
        logf.write(f"Test run started: {datetime.utcnow().isoformat()}Z\n")
        for fname in sorted(os.listdir(os.path.join(ROOT, 'tests'))):
            if not fname.endswith('.py'):
                continue
            fpath = os.path.join(ROOT, 'tests', fname)
            logf.write(f"\n--- Running {fname} ---\n")
            proc = subprocess.run([env_python, fpath], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            out = proc.stdout.decode('utf-8', errors='replace')
            logf.write(out)
            logf.write(f"Exit code: {proc.returncode}\n")
        logf.write(f"Test run finished: {datetime.utcnow().isoformat()}Z\n")

def append_readme(env_dir, env_python):
    readme = os.path.join(ROOT, 'README.md')
    py_ver = subprocess.check_output([env_python, '--version']).decode().strip()
    pip_ver = subprocess.check_output([env_python, '-m', 'pip', '--version']).decode().strip()
    with open(readme, 'a', encoding='utf-8') as f:
        f.write('\n')
        f.write('Environment created by auto_test.py\n')
        f.write(f'- Path: {env_dir}\n')
        f.write(f'- Python: {py_ver}\n')
        f.write(f'- Pip: {pip_ver}\n')

def main():
    # Try to detect VSCode selected interpreter via environment variable fallback, but always create a new external env
    base_python = os.environ.get('VSCODE_PYTHON') or None
    env_dir = make_env(base_python)
    env_python = get_env_python(env_dir)
    try:
        install_requirements(env_python)
    except Exception:
        print('Failed to install requirements; cleaning up environment and re-raising error')
        shutil.rmtree(env_dir, ignore_errors=True)
        raise

    logfile = os.path.join(ROOT, 'logs', 'test_run.log')
    run_tests(env_python, logfile)
    append_readme(env_dir, env_python)
    print('Done. Logs written to', logfile)

if __name__ == '__main__':
    main()
