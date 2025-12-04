@echo off
REM run_test.bat - Test runner script for Windows

setlocal enabledelayedexpansion

echo.
echo ======================================
echo Running Tests
echo ======================================
echo.

REM Create logs directory
if not exist logs mkdir logs

REM Run tests
echo Executing test cases...

python tests\case_1.py >> logs\test_run.log 2>&1
if %errorlevel% equ 0 (
    echo. [OK] case_1.py passed
) else (
    echo. [FAIL] case_1.py failed
)

python tests\case_2.py >> logs\test_run.log 2>&1
if %errorlevel% equ 0 (
    echo. [OK] case_2.py passed
) else (
    echo. [FAIL] case_2.py failed
)

python tests\case_3.py >> logs\test_run.log 2>&1
if %errorlevel% equ 0 (
    echo. [OK] case_3.py passed
) else (
    echo. [FAIL] case_3.py failed
)

echo.
echo ======================================
echo Test execution complete!
echo ======================================
echo. Results written to: logs\test_run.log
echo.
