@echo off
if not exist logs mkdir logs
python auto_test.py > logs\test_run.log 2>&1
type logs\test_run.log
