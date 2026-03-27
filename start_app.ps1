# SLMBot Startup Script
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  SLMBot Application Startup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check MongoDB
Write-Host "[1/3] Checking MongoDB..." -ForegroundColor Yellow
$mongoRunning = Test-NetConnection -ComputerName localhost -Port 27017 -InformationLevel Quiet -WarningAction SilentlyContinue
if ($mongoRunning) {
    Write-Host "  ✓ MongoDB is running" -ForegroundColor Green
} else {
    Write-Host "  ✗ MongoDB is not running. Starting..." -ForegroundColor Red
    Start-Service -Name MongoDB -ErrorAction SilentlyContinue
    Start-Sleep -Seconds 2
    $mongoRunning = Test-NetConnection -ComputerName localhost -Port 27017 -InformationLevel Quiet -WarningAction SilentlyContinue
    if ($mongoRunning) {
        Write-Host "  ✓ MongoDB started successfully" -ForegroundColor Green
    } else {
        Write-Host "  ✗ Failed to start MongoDB. Please start it manually." -ForegroundColor Red
        exit 1
    }
}

# Check Backend
Write-Host "[2/3] Checking Backend API..." -ForegroundColor Yellow
$backendRunning = Test-NetConnection -ComputerName localhost -Port 8000 -InformationLevel Quiet -WarningAction SilentlyContinue
if ($backendRunning) {
    Write-Host "  ✓ Backend API is running" -ForegroundColor Green
} else {
    Write-Host "  ✗ Backend API is not running. Starting..." -ForegroundColor Red
    $backendPath = Join-Path $PSScriptRoot "backend"
    Start-Process -FilePath "python" -ArgumentList "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000" -WorkingDirectory $backendPath -WindowStyle Minimized
    Start-Sleep -Seconds 3
    $backendRunning = Test-NetConnection -ComputerName localhost -Port 8000 -InformationLevel Quiet -WarningAction SilentlyContinue
    if ($backendRunning) {
        Write-Host "  ✓ Backend API started successfully" -ForegroundColor Green
    } else {
        Write-Host "  ✗ Failed to start Backend API" -ForegroundColor Red
        exit 1
    }
}

# Check Frontend
Write-Host "[3/3] Checking Frontend Server..." -ForegroundColor Yellow
$frontendRunning = Test-NetConnection -ComputerName localhost -Port 5173 -InformationLevel Quiet -WarningAction SilentlyContinue
if ($frontendRunning) {
    Write-Host "  ✓ Frontend server is running" -ForegroundColor Green
} else {
    Write-Host "  ✗ Frontend server is not running. Starting..." -ForegroundColor Red
    Start-Process -FilePath "python" -ArgumentList "-m", "http.server", "5173" -WorkingDirectory $PSScriptRoot -WindowStyle Minimized
    Start-Sleep -Seconds 2
    $frontendRunning = Test-NetConnection -ComputerName localhost -Port 5173 -InformationLevel Quiet -WarningAction SilentlyContinue
    if ($frontendRunning) {
        Write-Host "  ✓ Frontend server started successfully" -ForegroundColor Green
    } else {
        Write-Host "  ✗ Failed to start Frontend server" -ForegroundColor Red
        exit 1
    }
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Application Status: RUNNING" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Access the application at:" -ForegroundColor White
Write-Host "  Frontend:  http://localhost:5173/frontend/" -ForegroundColor Cyan
Write-Host "  API Docs:  http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host "  Health:    http://localhost:8000/health" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Ctrl+C to stop all services" -ForegroundColor Yellow
Write-Host ""

# Test API
Write-Host "Testing API connection..." -ForegroundColor Yellow
try {
    $response = Invoke-WebRequest -Uri "http://localhost:8000/health" -UseBasicParsing -TimeoutSec 5
    if ($response.StatusCode -eq 200) {
        Write-Host "  ✓ API is responding correctly" -ForegroundColor Green
    }
} catch {
    Write-Host "  ✗ API test failed: $_" -ForegroundColor Red
}

Write-Host ""
Write-Host "Application is ready to use!" -ForegroundColor Green
