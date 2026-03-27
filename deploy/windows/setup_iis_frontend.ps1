param(
  [string]$SiteName = "SLMBotFrontend",
  [string]$PhysicalPath = "c:\Users\Acer\OneDrive\Desktop\SLMBot\frontend",
  [int]$Port = 8080
)

$ErrorActionPreference = "Stop"

if (!(Test-Path $PhysicalPath)) {
  throw "PhysicalPath not found: $PhysicalPath"
}

Import-Module WebAdministration

if (Test-Path "IIS:\\Sites\\$SiteName") {
  throw "IIS site already exists: $SiteName"
}

New-WebAppPool -Name $SiteName | Out-Null
Set-ItemProperty "IIS:\\AppPools\\$SiteName" -Name managedRuntimeVersion -Value "" | Out-Null

New-Website -Name $SiteName -Port $Port -PhysicalPath $PhysicalPath -ApplicationPool $SiteName | Out-Null

Write-Host "OK"
Write-Host "Site: $SiteName"
Write-Host "Path: $PhysicalPath"
Write-Host "URL:  http://localhost:$Port/"
