<#
Creates a .venv inside the project, checks the Python version, adjusts behavior if needed, installs requirements, and runs tests.
Run from repository root in PowerShell with: .\create_venv.ps1
#>
Param()

Set-StrictMode -Version Latest

$venvDir = Join-Path -Path (Get-Location) -ChildPath '.venv'
if (-Not (Test-Path $venvDir)) {
    Write-Host "Creating virtual environment in $venvDir"
    python -m venv $venvDir
} else {
    Write-Host ".venv already exists at $venvDir"
}

$python = Join-Path $venvDir 'Scripts\python.exe'
if (-Not (Test-Path $python)) {
    throw "Python executable not found in $venvDir. Ensure 'python' is on PATH and venv creation succeeded."
}

$verInfo = & $python -c "import sys; print('.'.join(map(str, sys.version_info[:3])))" 2>$null
Write-Host "Detected venv Python: $verInfo"

$parts = $verInfo -split '\.' | ForEach-Object { [int]$_ }
$major = $parts[0]; $minor = $parts[1]

if ($major -lt 3 -or ($major -eq 3 -and $minor -lt 8)) {
    Write-Error "Python $verInfo is not supported by the recommended requirements. Please use Python 3.8+"
    exit 1
}

Write-Host "Installing requirements into venv..."
& $python -m pip install --upgrade pip setuptools wheel
& $python -m pip install -r requirements.txt

Write-Host "Running tests inside .venv and writing logs to logs/test_run.log"
if (-not (Test-Path logs)) { New-Item -Path logs -ItemType Directory | Out-Null }
$logfile = Join-Path (Get-Location) 'logs\test_run.log'
"Test run started: $(Get-Date -Format o)" | Out-File -FilePath $logfile -Encoding utf8

Get-ChildItem -Path .\tests -Filter *.py | ForEach-Object {
    $f = $_.FullName
    "Running $($_.Name)" | Tee-Object -FilePath $logfile -Append
    & $python $f 2>&1 | Tee-Object -FilePath $logfile -Append
}

"Test run finished: $(Get-Date -Format o)" | Tee-Object -FilePath $logfile -Append

Write-Host "Test run complete. See $logfile for details."
