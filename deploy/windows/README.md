# Windows Deployment (No Docker)

## Backend as Service

### Step 1: Create venv + install deps

Run PowerShell as Administrator:

```powershell
.\deploy\windows\setup_backend_venv.ps1
```

### Step 2A (Recommended): Install via NSSM

1. Download NSSM and place `nssm.exe` somewhere like `C:\Tools\nssm\win64\nssm.exe`
2. Run:

```powershell
.\deploy\windows\install_nssm_service.ps1 -NssmExe "C:\Tools\nssm\win64\nssm.exe"
```

### Step 2B (Alternative): Install via Task Scheduler

```powershell
.\deploy\windows\install_task_scheduler.ps1
```

## Frontend on IIS (Static)

Run PowerShell as Administrator:

```powershell
.\deploy\windows\setup_iis_frontend.ps1 -Port 8080
```

Then open:

- http://localhost:8080/

## Notes

- MongoDB must be running (Windows service `MongoDB`).
- If you serve the frontend on a different port, ensure `backend/.env` contains that origin in `CORS_ORIGINS`.
- Frontend decides API base URL like this:
  - `localStorage.SLMBOT_API_BASE` (if set)
  - else uses `http(s)://<current-host>:8000`
