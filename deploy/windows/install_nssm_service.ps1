param(
  [string]$NssmExe = "C:\\Tools\\nssm\\win64\\nssm.exe",
  [string]$ServiceName = "SLMBotAPI",
  [string]$BackendPath = "c:\Users\Acer\OneDrive\Desktop\SLMBot\backend",
  [int]$Port = 8000
)

$ErrorActionPreference = "Stop"

if (!(Test-Path $NssmExe)) {
  throw "nssm.exe not found: $NssmExe"
}
if (!(Test-Path $BackendPath)) {
  throw "BackendPath not found: $BackendPath"
}

$VenvPython = Join-Path $BackendPath ".venv\\Scripts\\python.exe"
if (!(Test-Path $VenvPython)) {
  throw "Venv python not found. Run setup_backend_venv.ps1 first. Expected: $VenvPython"
}

$LogsDir = Join-Path (Split-Path $BackendPath -Parent) "logs"
New-Item -ItemType Directory -Force -Path $LogsDir | Out-Null

$OutLog = Join-Path $LogsDir "api.out.log"
$ErrLog = Join-Path $LogsDir "api.err.log"

# Collect env vars from backend/.env
$EnvFile = Join-Path $BackendPath ".env"
$EnvLines = @()
if (Test-Path $EnvFile) {
  $raw = Get-Content $EnvFile -ErrorAction Stop
  foreach ($ln in $raw) {
    $t = $ln.Trim()
    if (!$t) { continue }
    if ($t.StartsWith("#")) { continue }
    if ($t -match "^[A-Za-z_][A-Za-z0-9_]*=") {
      $EnvLines += $t
    }
  }
}

$Args = "-m uvicorn app.main:app --host 0.0.0.0 --port $Port"

& $NssmExe install $ServiceName $VenvPython $Args
& $NssmExe set $ServiceName AppDirectory $BackendPath
& $NssmExe set $ServiceName AppStdout $OutLog
& $NssmExe set $ServiceName AppStderr $ErrLog
& $NssmExe set $ServiceName DependOnService MongoDB

if ($EnvLines.Count -gt 0) {
  $envBlock = ($EnvLines -join "`r`n")
  & $NssmExe set $ServiceName AppEnvironmentExtra $envBlock
}

& $NssmExe start $ServiceName

Write-Host "OK"
Write-Host "Service installed and started: $ServiceName"
Write-Host "Health: http://localhost:$Port/health"
Write-Host "Logs:   $LogsDir"
