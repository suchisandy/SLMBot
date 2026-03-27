param(
  [string]$BackendPath = "c:\Users\Acer\OneDrive\Desktop\SLMBot\backend",
  [string]$PythonExe = "python"
)

$ErrorActionPreference = "Stop"

if (!(Test-Path $BackendPath)) {
  throw "BackendPath not found: $BackendPath"
}

$VenvPath = Join-Path $BackendPath ".venv"

Write-Host "Creating venv at $VenvPath"
& $PythonExe -m venv $VenvPath

$VenvPython = Join-Path $VenvPath "Scripts\python.exe"
if (!(Test-Path $VenvPython)) {
  throw "Venv python not found: $VenvPython"
}

Write-Host "Upgrading pip"
& $VenvPython -m pip install --upgrade pip

Write-Host "Installing requirements"
& $VenvPython -m pip install -r (Join-Path $BackendPath "requirements.txt")

Write-Host "OK"
Write-Host "Venv Python: $VenvPython"
