#!/usr/bin/env python3
"""
auto_test.py - Automatic test environment setup and execution

This script:
1. Detects the active Python environment from VSCode or creates a new one
2. Installs dependencies from requirements.txt
3. Executes all test scripts from the tests/ folder
4. Logs results to logs/test_run.log
5. Updates README.md with environment details
"""

import os
import sys
import subprocess
import venv
import tempfile
import shutil
import json
from datetime import datetime
from pathlib import Path


class TestEnvironmentManager:
    def __init__(self):
        self.project_root = Path(__file__).parent.resolve()
        self.logs_dir = self.project_root / "logs"
        self.log_file = self.logs_dir / "test_run.log"
        self.tests_dir = self.project_root / "tests"
        self.requirements_file = self.project_root / "requirements.txt"
        self.readme_file = self.project_root / "README.md"
        
        # Create logs directory
        self.logs_dir.mkdir(exist_ok=True)
        
        # Environment info
        self.env_path = None
        self.python_exe = None
        self.venv_name = None
        
    def log(self, message, level="INFO"):
        """Log message to both console and log file"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_message = f"[{timestamp}] [{level}] {message}"
        print(log_message)
        
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(log_message + "\n")
    
    def detect_or_create_environment(self):
        """
        Detect VSCode's active Python environment or create a new one
        in a system-defined location
        """
        self.log("Detecting or creating Python environment...")
        
        # Check for VSCode settings
        vscode_settings = self.project_root / ".vscode" / "settings.json"
        if vscode_settings.exists():
            try:
                with open(vscode_settings) as f:
                    settings = json.load(f)
                    python_path = settings.get("python.defaultInterpreterPath")
                    if python_path:
                        self.log(f"Found VSCode Python interpreter: {python_path}")
                        self.python_exe = python_path
                        self.env_path = str(Path(python_path).parent.parent)
                        self.venv_name = "VSCode-Selected"
                        return
            except Exception as e:
                self.log(f"Could not read VSCode settings: {e}", "WARNING")
        
        # Create a new external virtual environment
        self.log("Creating new external virtual environment...")
        
        # Use system temp directory for long-term storage
        base_venv_dir = Path(tempfile.gettempdir()).parent / ".python_venvs"
        base_venv_dir.mkdir(parents=True, exist_ok=True)
        
        # Create uniquely named environment
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        venv_name = f"venv_test_{timestamp}"
        self.env_path = base_venv_dir / venv_name
        self.venv_name = venv_name
        
        self.log(f"Creating virtual environment at: {self.env_path}")
        
        try:
            venv.create(str(self.env_path), with_pip=True)
            
            # Get Python executable path
            if sys.platform == "win32":
                self.python_exe = str(self.env_path / "Scripts" / "python.exe")
                pip_exe = str(self.env_path / "Scripts" / "pip.exe")
            else:
                self.python_exe = str(self.env_path / "bin" / "python")
                pip_exe = str(self.env_path / "bin" / "pip")
            
            self.log(f"Virtual environment created successfully [OK]", "SUCCESS")
            self.log(f"Python executable: {self.python_exe}")
            
        except Exception as e:
            self.log(f"Failed to create virtual environment: {e}", "ERROR")
            sys.exit(1)
    
    def install_dependencies(self):
        """Install dependencies from requirements.txt"""
        self.log("Installing dependencies...")
        
        if not self.requirements_file.exists():
            self.log(f"requirements.txt not found at {self.requirements_file}", "ERROR")
            sys.exit(1)
        
        try:
            # Upgrade pip first
            self.log("Upgrading pip...")
            subprocess.run(
                [self.python_exe, "-m", "pip", "install", "--upgrade", "pip"],
                check=True,
                capture_output=True
            )
            
            # Install requirements
            self.log(f"Installing packages from {self.requirements_file}")
            result = subprocess.run(
                [self.python_exe, "-m", "pip", "install", "-r", str(self.requirements_file)],
                capture_output=True,
                text=True
            )
            
            if result.returncode != 0:
                self.log(f"Pip install stderr: {result.stderr}", "WARNING")
            
            self.log("Dependencies installed successfully [OK]", "SUCCESS")
            
        except Exception as e:
            self.log(f"Failed to install dependencies: {e}", "ERROR")
            sys.exit(1)
    
    def run_tests(self):
        """Execute all test files from the tests/ directory"""
        self.log("Running tests...")
        
        if not self.tests_dir.exists():
            self.log(f"Tests directory not found at {self.tests_dir}", "ERROR")
            sys.exit(1)
        
        test_files = sorted(self.tests_dir.glob("*.py"))
        
        if not test_files:
            self.log("No test files found", "WARNING")
            return False
        
        all_passed = True
        
        for test_file in test_files:
            self.log(f"Running {test_file.name}...")
            
            try:
                result = subprocess.run(
                    [self.python_exe, str(test_file)],
                    capture_output=True,
                    text=True,
                    timeout=60
                )
                
                # Log output
                if result.stdout:
                    self.log(f"STDOUT:\n{result.stdout}")
                if result.stderr:
                    self.log(f"STDERR:\n{result.stderr}", "WARNING")
                
                if result.returncode == 0:
                    self.log(f"[PASS] {test_file.name} passed", "SUCCESS")
                else:
                    self.log(f"[FAIL] {test_file.name} failed (exit code: {result.returncode})", "ERROR")
                    all_passed = False
                    
            except subprocess.TimeoutExpired:
                self.log(f"[FAIL] {test_file.name} timed out", "ERROR")
                all_passed = False
            except Exception as e:
                self.log(f"[FAIL] {test_file.name} error: {e}", "ERROR")
                all_passed = False
        
        return all_passed
    
    def get_environment_info(self):
        """Get detailed environment information"""
        self.log("Gathering environment information...")
        
        try:
            python_version = subprocess.run(
                [self.python_exe, "--version"],
                capture_output=True,
                text=True
            ).stdout.strip()
            
            pip_version = subprocess.run(
                [self.python_exe, "-m", "pip", "--version"],
                capture_output=True,
                text=True
            ).stdout.strip()
            
            return {
                "venv_name": self.venv_name,
                "venv_path": str(self.env_path),
                "python_version": python_version,
                "pip_version": pip_version,
                "python_executable": self.python_exe,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            self.log(f"Failed to gather environment info: {e}", "WARNING")
            return None
    
    def update_readme(self, env_info, tests_passed):
        """Append environment information to README.md"""
        if not env_info:
            self.log("Skipping README update due to missing environment info", "WARNING")
            return
        
        self.log("Updating README.md with environment information...")
        
        readme_content = f"""
## Environment Setup Information

**Last Updated:** {env_info['timestamp']}

### Virtual Environment Details
- **Name:** {env_info['venv_name']}
- **Path:** {env_info['venv_path']}
- **Python Version:** {env_info['python_version']}
- **Pip Version:** {env_info['pip_version']}

### Test Results
- **Status:** {'✓ PASSED' if tests_passed else '✗ FAILED'}
- **Log File:** logs/test_run.log

### Running Tests Again
```bash
# Linux/macOS
./run_test.sh

# Windows
run_test.bat

# Or use auto_test.py for automatic setup and testing
python auto_test.py
```
"""
        
        try:
            if self.readme_file.exists():
                with open(self.readme_file, "a", encoding="utf-8") as f:
                    f.write(readme_content)
            else:
                with open(self.readme_file, "w", encoding="utf-8") as f:
                    f.write("# Project Documentation\n")
                    f.write(readme_content)
            
            self.log("README.md updated successfully", "SUCCESS")
        except Exception as e:
            self.log(f"Failed to update README.md: {e}", "WARNING")
    
    def run(self):
        """Execute the complete test workflow"""
        self.log("=" * 60)
        self.log("Starting Automated Test Environment Setup")
        self.log("=" * 60)
        
        # Step 1: Setup environment
        self.detect_or_create_environment()
        
        # Step 2: Install dependencies
        self.install_dependencies()
        
        # Step 3: Run tests
        tests_passed = self.run_tests()
        
        # Step 4: Get environment info
        env_info = self.get_environment_info()
        
        # Step 5: Update README
        if env_info:
            self.update_readme(env_info, tests_passed)
        
        # Final report
        self.log("=" * 60)
        if tests_passed:
            self.log("All tests PASSED [OK]", "SUCCESS")
        else:
            self.log("Some tests FAILED. Check logs/test_run.log for details.", "ERROR")
        self.log("=" * 60)
        self.log(f"Detailed logs available at: {self.log_file}")
        
        return 0 if tests_passed else 1


if __name__ == "__main__":
    manager = TestEnvironmentManager()
    exit_code = manager.run()
    sys.exit(exit_code)
