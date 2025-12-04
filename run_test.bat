@echo off
setlocal enabledelayedexpansion
set VENV_DIR=%USERPROFILE%\.venvs\v_jianzhangdong_case1_env

if not exist "%VENV_DIR%" (
  echo Creating virtual environment at %VENV_DIR%
  py -m venv "%VENV_DIR%"
  if errorlevel 1 goto :error
  call "%VENV_DIR%\Scripts\activate.bat"
  python -m pip install --upgrade pip
  python -m pip install --only-binary=:all: -r requirements.txt
) else (
  call "%VENV_DIR%\Scripts\activate.bat"
)

echo Running tests...
set PYTHONPATH=%CD%;%PYTHONPATH%
for %%f in (tests\*.py) do (
  echo Executing %%f
  python "%%f" || goto :error
)

echo All tests completed.
goto :eof

:error
echo Test run failed.
exit /b 1
