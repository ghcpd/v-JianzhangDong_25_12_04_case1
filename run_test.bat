@echo off
if not exist logs mkdir logs
set LOGFILE=logs\test_run.log
echo Test run started: %date% %time% > %LOGFILE%

for %%f in (tests\*.py) do (
  echo Running %%f >> %LOGFILE%
  python "%%f" >> %LOGFILE% 2>&1
)

echo Test run finished: %date% %time% >> %LOGFILE%
