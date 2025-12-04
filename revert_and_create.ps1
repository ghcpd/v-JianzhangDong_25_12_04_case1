<#
Revert requirements.txt from requirements_backup.txt and create a .venv in the project and run tests.
Run from repository root: .\revert_and_create.ps1
#>

Set-StrictMode -Version Latest

$backup = Join-Path (Get-Location) 'requirements_backup.txt'
$target = Join-Path (Get-Location) 'requirements.txt'

if (-Not (Test-Path $backup)) {
    throw "Backup file not found: $backup"
}

Write-Host "Restoring $target from $backup"
Copy-Item -Path $backup -Destination $target -Force

Write-Host "Now creating .venv and installing reverted requirements"
.\create_venv.ps1
 
