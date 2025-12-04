@echo off
REM setup_env.bat - Complete environment setup script for Windows

setlocal enabledelayedexpansion

set VENV_PATH=C:\Users\v-jiandong\.venv_project
set PROJECT_PATH=d:\vscoderprojects\v-JianzhangDong_25_12_04_case1\haiku-4.5\v-JianzhangDong_25_12_04_case1
set REQUIREMENTS=%PROJECT_PATH%\requirements.txt

echo.
echo ======================================
echo Environment Setup
echo ======================================
echo.

REM Check if virtual environment exists
if exist "%VENV_PATH%" (
    echo Virtual environment already exists at: %VENV_PATH%
) else (
    echo Creating virtual environment...
    python -m venv "%VENV_PATH%"
    if %errorlevel% neq 0 (
        echo Error: Failed to create virtual environment
        exit /b 1
    )
    echo Virtual environment created successfully
)

echo.
echo Activating virtual environment and upgrading pip...
call "%VENV_PATH%\Scripts\activate.bat"
python -m pip install --upgrade pip -q

echo.
echo Installing dependencies from requirements.txt...
echo This may take several minutes due to numpy/scipy compilation...
python -m pip install -r "%REQUIREMENTS%"

if %errorlevel% neq 0 (
    echo Error: Failed to install dependencies
    exit /b 1
)

echo.
echo ======================================
echo Environment Setup Complete!
echo ======================================
echo.
python --version
pip --version
pip list

echo.
echo To activate this environment later, run:
echo "%VENV_PATH%\Scripts\activate.bat"
echo.
