import os
import sys
import subprocess
import venv
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).parent.resolve()
LOGS = ROOT / 'logs'
try:
    LOGS.mkdir(exist_ok=True)
except Exception:
    # permission denied or similar - fall back to a writable temp dir
    tmp = Path(tempfile.mkdtemp(prefix='project-logs-'))
    LOGS = tmp
LOG = LOGS / 'test_run.log'

def run(cmd, env=None, capture=False):
    print(f"Running: {' '.join(cmd)}")
    if capture:
        return subprocess.run(cmd, check=False, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env)
    else:
        return subprocess.run(cmd, check=False, env=env)

def create_external_env():
    tmpdir = Path(tempfile.mkdtemp(prefix='project-env-'))
    env_dir = tmpdir / 'env'
    builder = venv.EnvBuilder(with_pip=True)
    builder.create(env_dir)
    if os.name == 'nt':
        python_bin = env_dir / 'Scripts' / 'python.exe'
        pip_bin = env_dir / 'Scripts' / 'pip.exe'
    else:
        python_bin = env_dir / 'bin' / 'python'
        pip_bin = env_dir / 'bin' / 'pip'
    return str(env_dir), str(python_bin), str(pip_bin)

def install_requirements(pip_bin):
    # Prefer binary wheels to avoid long source builds on Windows
    cmd = [pip_bin, 'install', '--upgrade', 'pip', 'setuptools', 'wheel']
    run(cmd)
    cmd = [pip_bin, 'install', '--no-cache-dir', '--prefer-binary', '-r', str(ROOT / 'requirements.txt')]
    # Run and capture output so we can write it to the project log
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=os.environ.copy())
    out = proc.stdout.decode('utf-8', errors='replace')
    try:
        with open(LOG, 'a', encoding='utf-8') as lf:
            lf.write('\n--- pip install output ---\n')
            lf.write(out)
            lf.write('\n--- end pip output ---\n')
    except Exception:
        print('pip install output:')
        print(out)
    if proc.returncode != 0:
        raise RuntimeError('pip install returned non-zero exit code')

def run_tests(python_bin, env=None):
    tests_dir = ROOT / 'tests'
    if not tests_dir.exists():
        print('No tests/ directory found.')
        return 1
    test_files = sorted([str(p) for p in tests_dir.glob('*.py')])
    if not test_files:
        print('No test scripts found in tests/.')
        return 1
    results = []
    for t in test_files:
        print(f'Executing test: {t}')
        proc = subprocess.run([python_bin, t], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env)
        out = proc.stdout.decode('utf-8', errors='replace')
        results.append({'test': t, 'returncode': proc.returncode, 'output': out})
    return results

def append_readme(env_dir, python_bin):
    readme = ROOT / 'README.md'
    py_ver = subprocess.check_output([python_bin, '--version']).decode().strip()
    pip_ver = subprocess.check_output([python_bin, '-m', 'pip', '--version']).decode().strip()
    entry = f"\nEnvironment: {env_dir}\nPython: {py_ver}\nPip: {pip_ver}\n"
    with open(readme, 'a', encoding='utf-8') as f:
        f.write(entry)

def main():
    env_dir, python_bin, pip_bin = create_external_env()
    try:
        with open(LOG, 'a', encoding='utf-8') as lf:
            lf.write(f'Created environment: {env_dir}\n')
            lf.write(f'Python executable: {python_bin}\n')
    except Exception as e:
        print(f'Warning: could not write to log at {LOG}: {e}')
    # Ensure subprocesses can import the project package
    run_env = os.environ.copy()
    run_env['PYTHONPATH'] = str(ROOT)
    install_requirements(pip_bin)
    results = run_tests(python_bin, env=run_env)
    try:
        with open(LOG, 'a', encoding='utf-8') as lf:
            if isinstance(results, int):
                lf.write('No tests run or error finding tests.\n')
                print('No tests run or error finding tests.')
                sys.exit(1)
            for r in results:
                lf.write(f"== Test: {r['test']} returncode={r['returncode']}\n")
                lf.write(r['output'])
                lf.write('\n')
    except Exception as e:
        print(f'Warning: could not append test results to {LOG}: {e}')
        # As a fallback, write results to stdout so run_test.bat can capture them
        for r in results:
            print(f"== Test: {r['test']} returncode={r['returncode']}")
            print(r['output'])
    try:
        append_readme(env_dir, python_bin)
    except Exception as e:
        print('Failed to append README:', e)
    print(f'Test run complete. Logs written to {LOG}')

if __name__ == '__main__':
    main()
