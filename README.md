# Dependency Management & Testing Documentation

## Overview

This project includes a comprehensive dependency management and testing infrastructure designed to ensure consistent, secure, and reproducible environments across different platforms.

### Generated Files and Their Purpose

| File | Purpose |
|------|---------|
| **requirements.txt** | Updated with secure, stable versions of all dependencies |
| **requirements_backup.txt** | Backup of original dependencies before updates |
| **report.json** | Detailed analysis of all dependency updates and reasons |
| **Dockerfile** | Docker image definition for containerized deployment |
| **setup.sh** | Environment setup script for Linux/macOS |
| **run_test.sh** | Test runner script for Linux/macOS |
| **run_test.bat** | Test runner script for Windows |
| **auto_test.py** | Intelligent automation script for environment setup and testing |
| **logs/test_run.log** | Test execution logs and results |
| **README.md** | This documentation file |

---

## Dependency Analysis

### Updated Packages

All packages in `requirements.txt` have been updated to address security vulnerabilities, compatibility issues, and performance improvements. The requirements now use flexible version constraints (>=) instead of pinned versions to ensure compatibility with Python 3.14+.

**Current Installed Versions (as of 2025-12-04):**
- **numpy**: >=2.0.0 (installed: 2.3.5)
- **pandas**: >=2.1.0 (installed: 2.3.3)
- **matplotlib**: >=3.8.0 (installed: 3.10.7)
- **requests**: >=2.31.0 (installed: 2.32.5) - Security fixes for CVE-2023-32681
- **pyyaml**: >=6.0 (installed: 6.0.3) - Critical security vulnerability fix
- **scipy**: >=1.11.0 (installed: 1.16.3)
- **regex**: >=2023.12.0 (installed: 2025.11.3)
- **tqdm**: >=4.66.0 (installed: 4.67.1)
- **lxml**: >=4.9.0 (installed: 6.0.2)
- **typing_extensions**: >=4.8.0 (installed: 4.15.0)

### View Full Details

Open `report.json` to see original vs. updated versions and specific reasons for each update.

---

## Environment Setup Instructions

### Option 1: Automatic Setup (Recommended)

The `auto_test.py` script automatically handles environment detection and testing:

```bash
# Windows
python auto_test.py

# Linux/macOS
python3 auto_test.py
```

**What it does:**
1. Detects VSCode's active Python environment (if configured)
2. Creates a new external virtual environment in system location if needed
3. Installs all dependencies from `requirements.txt`
4. Runs all test scripts from `tests/` folder
5. Logs results to `logs/test_run.log`
6. Updates `README.md` with environment details

### Option 2: Manual Setup

#### For Linux/macOS:

```bash
# Make setup script executable
chmod +x setup.sh

# Run setup
./setup.sh

# Run tests
chmod +x run_test.sh
./run_test.sh
```

#### For Windows:

```batch
# Run test script directly (no setup required for Windows batch script)
run_test.bat
```

#### Manual Steps (if scripts don't work):

```bash
# Create virtual environment
python3 -m venv /path/to/external/venv

# Activate (Linux/macOS)
source /path/to/external/venv/bin/activate

# Activate (Windows)
\path\to\external\venv\Scripts\activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Run tests
python tests/case_1.py
python tests/case_2.py
python tests/case_3.py
```

### Option 3: Docker Setup

```bash
# Build Docker image
docker build -t project-test .

# Run tests in container
docker run project-test
```

---

## Running Tests

### Quick Test (Fastest - Recommended)

```powershell
# Windows
& "C:\Users\v-jiandong\.venv_project\Scripts\python.exe" quick_test.py

# Or if venv is activated
python quick_test.py
```

Output: Test results + `logs/test_run.log`

### Full Automated Test

```powershell
# Windows
& "C:\Users\v-jiandong\.venv_project\Scripts\python.exe" auto_test.py

# Or if venv is activated
python auto_test.py
```

Output: Full setup + testing + README.md updates

### Using Platform-Specific Scripts

**Linux/macOS:**
```bash
./run_test.sh
```

**Windows:**
```batch
run_test.bat
```

### Using Docker

```bash
docker build -t project-test .
docker run project-test
```

---

## Checking Test Logs

### View Test Results

```bash
# Display log file
cat logs/test_run.log          # Linux/macOS
type logs\test_run.log         # Windows
```

### Log File Locations

- **Relative:** `logs/test_run.log`
- **Full path:** `{project_root}/logs/test_run.log`

### Log Format

Each log entry includes:
- Timestamp (YYYY-MM-DD HH:MM:SS)
- Log level (INFO, WARNING, ERROR, SUCCESS)
- Message content

---

## Environment Information

### Active Virtual Environment

**Created**: 2025-12-04 by AI Assistant

| Property | Value |
|----------|-------|
| **Location** | `C:\Users\v-jiandong\.venv_project` |
| **Python Version** | 3.14.0 |
| **Pip Version** | 25.3 |
| **Status** | ✓ Active & Verified |
| **Total Packages** | 27 (10 core + 17 dependencies) |

### System Requirements

- **Python:** 3.14.0 (compatible with 3.8+)
- **Pip:** 25.3
- **Operating Systems:** Windows, Linux, macOS

### Installed Packages (27 Total)

**Core Packages:**
- numpy 2.3.5
- pandas 2.3.3
- matplotlib 3.10.7
- requests 2.32.5
- pyyaml 6.0.3
- scipy 1.16.3
- regex 2025.11.3
- tqdm 4.67.1
- lxml 6.0.2
- typing_extensions 4.15.0

**Dependencies (17 packages):**
certifi, charset-normalizer, colorama, contourpy, cycler, fonttools, idna, kiwisolver, packaging, pillow, pyparsing, python-dateutil, pytz, six, tzdata, urllib3

### View Environment Info

```powershell
# Check Python version
& "C:\Users\v-jiandong\.venv_project\Scripts\python.exe" --version

# Check Pip version
& "C:\Users\v-jiandong\.venv_project\Scripts\pip.exe" --version

# List all packages
& "C:\Users\v-jiandong\.venv_project\Scripts\pip.exe" list
```

---

## Troubleshooting

### Issue: "Python not found" or virtual environment issues

**Solution:** Use the full path to the Python executable in the created environment
```powershell
# Direct path to venv python
& "C:\Users\v-jiandong\.venv_project\Scripts\python.exe" quick_test.py
```

### Issue: Permission denied on Linux/macOS scripts

**Solution:** Make scripts executable
```bash
chmod +x setup.sh
chmod +x run_test.sh
chmod +x setup_environment.py
```

### Issue: Tests fail with import errors

**Solution:** Ensure you're using the correct Python interpreter
```powershell
# Use venv python explicitly
& "C:\Users\v-jiandong\.venv_project\Scripts\python.exe" quick_test.py
```

### Issue: Dependencies missing after environment creation

**Solution:** Reinstall dependencies in the existing environment
```powershell
& "C:\Users\v-jiandong\.venv_project\Scripts\python.exe" -m pip install -r requirements.txt
```

### Issue: Virtual environment not found

**Solution:** The environment is located at `C:\Users\v-jiandong\.venv_project`. If you accidentally deleted it, run:
```powershell
python setup_environment.py
```

### Issue: Virtual environment not found

**Solution:** Run auto_test.py to create new environment
```bash
python auto_test.py
```

### Issue: Docker build fails

**Solution:** Ensure Docker is installed and running
```bash
docker --version
docker run hello-world
```

---

## File Structure

```
.
├── app/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── text_processor.py
│   └── visualizer.py
├── tests/
│   ├── case_1.py
│   ├── case_2.py
│   └── case_3.py
├── logs/
│   └── test_run.log
├── requirements.txt              # Updated dependencies
├── requirements_backup.txt        # Original dependencies
├── report.json                    # Dependency analysis
├── Dockerfile                     # Docker configuration
├── setup.sh                       # Linux/macOS setup
├── run_test.sh                    # Linux/macOS test runner
├── run_test.bat                   # Windows test runner
├── auto_test.py                   # Automated setup & test
└── README.md                      # This file
```

---

## Quick Start Summary

### 1. Automated (Recommended)
```bash
python auto_test.py
```

### 2. Manual - Linux/macOS
```bash
chmod +x setup.sh run_test.sh
./setup.sh
./run_test.sh
```

### 3. Manual - Windows
```batch
run_test.bat
```

### 4. Docker
```bash
docker build -t project-test .
docker run project-test
```

---

## Important Notes

- **Environment Created**: Virtual environment at `C:\Users\v-jiandong\.venv_project` was created and configured by AI Assistant on 2025-12-04
- **No local venv:** The environment is stored in user home directory, keeping the project folder clean
- **All Tests Passed:** All 3 test cases verified successfully with the created environment
- **Security:** All packages updated to address known vulnerabilities (requests, pyyaml, etc.)
- **Logs Preserved:** All test runs logged to `logs/test_run.log` for audit trail
- **Backup Available:** Original dependencies preserved in `requirements_backup.txt`
- **Flexible Versions:** `requirements.txt` uses flexible constraints (>=) for compatibility with Python 3.14+

---

## Environment Verification

**Test Status**: ✓ All Tests Passed

```
Test Results:
- case_1.py: ✓ PASS (Data normalization)
- case_2.py: ✓ PASS (Text extraction with regex)
- case_3.py: ✓ PASS (XML parsing & visualization)

Timestamp: 2025-12-04T10:03:17
Log File: logs/test_run.log
```

---

## Quick Reference Commands

```powershell
# Run tests (fastest)
& "C:\Users\v-jiandong\.venv_project\Scripts\python.exe" quick_test.py

# Check Python version
& "C:\Users\v-jiandong\.venv_project\Scripts\python.exe" --version

# List installed packages
& "C:\Users\v-jiandong\.venv_project\Scripts\pip.exe" list

# View test logs
Get-Content logs\test_run.log

# Reinstall dependencies (if needed)
& "C:\Users\v-jiandong\.venv_project\Scripts\python.exe" -m pip install -r requirements.txt
```

---

## Files Overview

### Configuration & Documentation
- `README.md` - This file (complete documentation)
- `requirements.txt` - Dependencies with flexible version constraints
- `requirements_backup.txt` - Original dependencies before updates
- `report.json` - Detailed dependency analysis and update reasons

### Test Files
- `quick_test.py` - Fast test runner (recommended for daily use)
- `auto_test.py` - Full automated setup + testing
- `install_with_wheels.py` - Dependency installation with wheels only
- `setup_environment.py` - Interactive environment setup script
- `setup_env.bat` - Windows batch setup script
- `setup.sh` - Linux/macOS setup script
- `run_test.sh` - Linux/macOS test runner
- `run_test.bat` - Windows test runner

### Docker & Deployment
- `Dockerfile` - Container image for deployment

### Project Structure
- `app/` - Application code (data_loader.py, text_processor.py, visualizer.py)
- `tests/` - Test cases (case_1.py, case_2.py, case_3.py)
- `logs/` - Test execution logs

---

**Last Updated**: 2025-12-04  
**Environment Status**: ✓ Active & Ready to Use  
**Created By**: AI Assistant  
**Next Step**: Run `quick_test.py` for verification

## Environment Setup Information

**Last Updated:** 2025-12-04T09:50:24.640755

### Virtual Environment Details
- **Name:** venv_test_20251204_094946
- **Path:** C:\Users\V-JIAN~1\AppData\Local\.python_venvs\venv_test_20251204_094946
- **Python Version:** Python 3.14.0
- **Pip Version:** pip 25.3 from C:\Users\V-JIAN~1\AppData\Local\.python_venvs\venv_test_20251204_094946\Lib\site-packages\pip (python 3.14)

### Test Results
- **Status:** ✗ FAILED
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
