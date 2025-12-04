import os
import sys
import subprocess
import tempfile
import shutil
import uuid
from pathlib import Path

# Constants
ROOT = Path(__file__).resolve().parent
REQUIREMENTS = ROOT / 'requirements.txt'
LOG_DIR = ROOT / 'logs'
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / 'test_run.log'
README = ROOT / 'README.md'


def run(cmd, env=None, capture_output=False):
    print(f"> {cmd}")
    return subprocess.run(cmd, shell=True, check=False, env=env, stdout=subprocess.PIPE if capture_output else None, stderr=subprocess.STDOUT if capture_output else None)


def create_external_venv(base_python=sys.executable):
    # Use system temp dir to create a unique, external environment
    base_tmp = Path(tempfile.gettempdir())
    env_name = f"env_{Path(base_python).stem}_{uuid.uuid4().hex[:8]}"
    env_path = base_tmp / env_name
    # ensure it's outside project
    if str(ROOT) in str(env_path):
        env_path = base_tmp / f"external_{uuid.uuid4().hex[:8]}"
    print(f"Creating external venv at: {env_path}")
    # Create venv using base_python
    res = run(f'"{base_python}" -m venv "{env_path}"')
    if res.returncode != 0:
        raise RuntimeError('Failed to create venv')
    return env_name, str(env_path)


def get_env_executables(env_path):
    if os.name == 'nt':
        python_bin = os.path.join(env_path, 'Scripts', 'python.exe')
        pip_bin = os.path.join(env_path, 'Scripts', 'pip.exe')
    else:
        python_bin = os.path.join(env_path, 'bin', 'python')
        pip_bin = os.path.join(env_path, 'bin', 'pip')
    return python_bin, pip_bin


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--local-venv', action='store_true', help='Create .venv inside project and run tests there')
    args = parser.parse_args()

    # Detect active Python (likely VSCode selection)
    active_py = sys.executable

    # If local venv requested, use project .venv; otherwise create external env
    if args.local_venv:
        print('Local .venv requested. Using project .venv')
        # Basic Python version check: wheels for many packages may not exist for very new Python versions
        v = tuple(map(int, sys.version.split()[0].split('.')))
        if v >= (3,14,0):
            print('Warning: Detected Python', sys.version.split()[0], "— prebuilt wheels for core packages may be unavailable. Consider using Docker or an earlier Python (3.11/3.12) to avoid compilation from source.")
        env_name = '.venv'
        env_path = str(ROOT / '.venv')
        # Create or reuse local .venv
        if not os.path.exists(env_path):
            res = run(f'"{active_py}" -m venv "{env_path}"')
            if res.returncode != 0:
                raise RuntimeError('Failed to create local .venv')
        python_bin, pip_bin = get_env_executables(env_path)
    else:
        # Create a fresh external venv
        env_name, env_path = create_external_venv(base_python=active_py)
        python_bin, pip_bin = get_env_executables(env_path)

    # Upgrade pip in new env and install requirements + test deps
    print('Upgrading pip and installing dependencies in new environment...')
    r = run(f'"{python_bin}" -m pip install --upgrade pip setuptools wheel', capture_output=True)
    with open(LOG_FILE, 'ab') as f:
        f.write(b'--- pip upgrade ---\n')
        if r.stdout:
            f.write(r.stdout)
        f.write(b'\n')
    if r.returncode != 0:
        print('Warning: pip upgrade failed; continuing')

    install_cmd = f'"{pip_bin}" install --prefer-binary -r "{REQUIREMENTS}" pytest packaging'
    r2 = run(install_cmd, capture_output=True)
    with open(LOG_FILE, 'ab') as f:
        f.write(b'--- pip install ---\n')
        if r2.stdout:
            f.write(r2.stdout)
        f.write(b'\n')
    if r2.returncode != 0:
        print('Dependency installation failed; check logs for details')

    # Run tests (use pytest if available)
    print('Running test suite...')
    test_cmd = f'"{python_bin}" -m pytest -q'
    proc = subprocess.run(test_cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)

    # Write logs
    LOG_DIR.mkdir(exist_ok=True)
    with open(LOG_FILE, 'ab') as f:
        f.write(b'--- Test Run ---\n')
        if proc.stdout:
            f.write(proc.stdout)
        f.write(b'\n')
    if proc.returncode != 0:
        print('Some tests failed. See logs for details')

    # Append environment info to README.md
    python_version = subprocess.run(f'"{python_bin}" --version', shell=True, stdout=subprocess.PIPE).stdout.decode().strip()
    pip_version = subprocess.run(f'"{pip_bin}" --version', shell=True, stdout=subprocess.PIPE).stdout.decode().strip()

    env_info = f"Environment: {env_name}\nPath: {os.path.abspath(env_path)}\nActive base Python: {active_py}\nPython in env: {python_version}\nPip in env: {pip_version}\n\n"
    with open(README, 'a', encoding='utf-8') as fh:
        fh.write('\n' + env_info)

    print('Tests complete. Logs written to', LOG_FILE)
    print('Environment info appended to README.md')

    # Keep new environment path in stdout for user reference
    print(f'New environment name: {env_name}')
    print(f'New environment path: {os.path.abspath(env_path)}')


if __name__ == '__main__':
    main()
