param(
  [string]$TaskName = "SLMBotAPI",
  [string]$BackendPath = "c:\Users\Acer\OneDrive\Desktop\SLMBot\backend",
  [int]$Port = 8000
)

$ErrorActionPreference = "Stop"

if (!(Test-Path $BackendPath)) {
  throw "BackendPath not found: $BackendPath"
}

$VenvPython = Join-Path $BackendPath ".venv\\Scripts\\python.exe"
if (!(Test-Path $VenvPython)) {
  throw "Venv python not found. Run setup_backend_venv.ps1 first. Expected: $VenvPython"
}

$Args = "-m uvicorn app.main:app --host 0.0.0.0 --port $Port"

$Action = New-ScheduledTaskAction -Execute $VenvPython -Argument $Args -WorkingDirectory $BackendPath
$Trigger = New-ScheduledTaskTrigger -AtStartup
$Settings = New-ScheduledTaskSettingsSet -RestartCount 10 -RestartInterval (New-TimeSpan -Minutes 1) -StartWhenAvailable

Register-ScheduledTask -TaskName $TaskName -Action $Action -Trigger $Trigger -Settings $Settings -RunLevel Highest -User "SYSTEM" -Force | Out-Null

Start-ScheduledTask -TaskName $TaskName

Write-Host "OK"
Write-Host "Task installed and started: $TaskName"
Write-Host "Health: http://localhost:$Port/health"
