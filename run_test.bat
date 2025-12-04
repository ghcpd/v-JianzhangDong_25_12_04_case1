@echo off
setlocal EnableExtensions EnableDelayedExpansion

set LOGDIR=logs
if not exist %LOGDIR% mkdir %LOGDIR%
set LOGFILE=%LOGDIR%\test_run.log

echo Starting tests: %date% %time%>>%LOGFILE%
python --version >>%LOGFILE% 2>&1
python -m pip --version >>%LOGFILE% 2>&1

echo Installing requirements...>>%LOGFILE%
python -m pip install --upgrade pip setuptools wheel >>%LOGFILE% 2>&1
python -m pip install -r requirements.txt >>%LOGFILE% 2>&1

set FAIL_COUNT=0
set PYTHONPATH=%CD%
for %%f in (tests\case_*.py) do (
  echo ---- Running %%f ---->>%LOGFILE%
  python %%f >>%LOGFILE% 2>&1
  if ERRORLEVEL 1 (
    echo %%f: FAILED>>%LOGFILE%
    set /a FAIL_COUNT+=1
  ) else (
    echo %%f: OK>>%LOGFILE%
  )
)

if %FAIL_COUNT% NEQ 0 (
  echo Test run completed with failures: %FAIL_COUNT%>>%LOGFILE%
  exit /b 1
)

echo All tests completed successfully.>>%LOGFILE%
