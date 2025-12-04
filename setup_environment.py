#!/usr/bin/env python3
"""
setup_environment.py - Complete environment setup script

This script:
1. Creates or uses existing virtual environment
2. Installs all dependencies from requirements.txt
3. Verifies installation
4. Displays environment information
"""

import os
import sys
import subprocess
import venv
from pathlib import Path


def main():
    project_root = Path(__file__).parent.resolve()
    venv_path = Path.home() / ".venv_project"
    requirements_file = project_root / "requirements.txt"
    
    print("=" * 70)
    print("Environment Setup Script")
    print("=" * 70)
    
    # Step 1: Create virtual environment
    print(f"\n[1/4] Creating/checking virtual environment...")
    print(f"      Location: {venv_path}")
    
    if not venv_path.exists():
        print("      Creating new virtual environment...")
        try:
            venv.create(str(venv_path), with_pip=True)
            print("      ✓ Virtual environment created")
        except Exception as e:
            print(f"      ✗ Error creating venv: {e}")
            return 1
    else:
        print("      ✓ Virtual environment already exists")
    
    # Get Python executable path
    if sys.platform == "win32":
        python_exe = venv_path / "Scripts" / "python.exe"
    else:
        python_exe = venv_path / "bin" / "python"
    
    if not python_exe.exists():
        print(f"      ✗ Python executable not found: {python_exe}")
        return 1
    
    # Step 2: Upgrade pip
    print(f"\n[2/4] Upgrading pip...")
    try:
        subprocess.run(
            [str(python_exe), "-m", "pip", "install", "--upgrade", "pip"],
            check=True,
            capture_output=True
        )
        print("      ✓ Pip upgraded")
    except subprocess.CalledProcessError as e:
        print(f"      ✗ Error upgrading pip: {e}")
        return 1
    
    # Step 3: Install requirements
    print(f"\n[3/4] Installing dependencies from {requirements_file.name}...")
    print("      This may take 2-5 minutes (numpy/scipy compilation)...")
    
    if not requirements_file.exists():
        print(f"      ✗ requirements.txt not found: {requirements_file}")
        return 1
    
    try:
        result = subprocess.run(
            [str(python_exe), "-m", "pip", "install", "-r", str(requirements_file)],
            capture_output=False,  # Show output in real-time
            text=True
        )
        
        if result.returncode != 0:
            print(f"      ✗ Error installing dependencies")
            return 1
        
        print("      ✓ Dependencies installed successfully")
    except Exception as e:
        print(f"      ✗ Error: {e}")
        return 1
    
    # Step 4: Verify installation
    print(f"\n[4/4] Verifying installation...")
    
    try:
        # Get Python version
        version_result = subprocess.run(
            [str(python_exe), "--version"],
            capture_output=True,
            text=True,
            check=True
        )
        python_version = version_result.stdout.strip()
        print(f"      Python: {python_version}")
        
        # Get pip version
        pip_result = subprocess.run(
            [str(python_exe), "-m", "pip", "--version"],
            capture_output=True,
            text=True,
            check=True
        )
        pip_version = pip_result.stdout.strip()
        print(f"      Pip: {pip_version}")
        
        # Get installed packages
        list_result = subprocess.run(
            [str(python_exe), "-m", "pip", "list"],
            capture_output=True,
            text=True,
            check=True
        )
        
        packages = list_result.stdout.strip().split('\n')
        print(f"\n      Installed {len(packages) - 2} packages:")
        
        # Show only our required packages
        required_packages = [
            "numpy", "pandas", "matplotlib", "requests", "pyyaml",
            "scipy", "regex", "tqdm", "lxml", "typing-extensions"
        ]
        
        for line in packages[2:]:  # Skip header lines
            for pkg in required_packages:
                if pkg.lower() in line.lower():
                    print(f"      ✓ {line}")
                    break
    
    except Exception as e:
        print(f"      ✗ Error verifying installation: {e}")
        return 1
    
    # Success message
    print("\n" + "=" * 70)
    print("Environment Setup Complete!")
    print("=" * 70)
    print(f"\nVirtual Environment Path: {venv_path}")
    print(f"Python Executable: {python_exe}")
    
    if sys.platform == "win32":
        print(f"\nTo activate this environment, run:")
        print(f'  {venv_path}\\Scripts\\activate.bat')
    else:
        print(f"\nTo activate this environment, run:")
        print(f'  source {venv_path}/bin/activate')
    
    print(f"\nTo run tests with this environment:")
    print(f"  {python_exe} {project_root / 'quick_test.py'}")
    
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
