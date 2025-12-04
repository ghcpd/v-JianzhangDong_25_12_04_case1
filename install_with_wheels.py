#!/usr/bin/env python3
"""
install_with_wheels.py - Install dependencies using pre-compiled wheels

This script installs all dependencies with --only-binary to avoid compilation.
"""

import subprocess
import sys
from pathlib import Path


def main():
    project_root = Path(__file__).parent.resolve()
    venv_path = Path.home() / ".venv_project"
    requirements_file = project_root / "requirements.txt"
    
    if sys.platform == "win32":
        python_exe = venv_path / "Scripts" / "python.exe"
    else:
        python_exe = venv_path / "bin" / "python"
    
    print("=" * 70)
    print("Installing Dependencies (Using Pre-compiled Wheels)")
    print("=" * 70)
    print()
    
    # First try to install with only binary wheels
    print("[1/2] Installing with pre-compiled wheels...")
    try:
        result = subprocess.run(
            [str(python_exe), "-m", "pip", "install", 
             "--only-binary", ":all:",
             "-r", str(requirements_file)],
            capture_output=False
        )
        
        if result.returncode == 0:
            print("\n[2/2] Verifying installation...")
            subprocess.run([str(python_exe), "-m", "pip", "list"])
            print("\n✓ Installation successful!")
            return 0
    except Exception as e:
        print(f"Error: {e}")
        return 1
    
    return 1


if __name__ == "__main__":
    sys.exit(main())
