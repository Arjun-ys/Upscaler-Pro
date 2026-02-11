# AI Image Upscaler - Quick Launch Script (PowerShell)
# ======================================================

Write-Host ""
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "  AI Image Upscaler - Starting..." -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""

# Check if virtual environment exists
if (-not (Test-Path "venv\Scripts\Activate.ps1")) {
    Write-Host "ERROR: Virtual environment not found!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please run setup first:" -ForegroundColor Yellow
    Write-Host "  1. python -m venv venv"
    Write-Host "  2. .\venv\Scripts\Activate.ps1"
    Write-Host "  3. pip install -r requirements.txt"
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Green
& ".\venv\Scripts\Activate.ps1"

if ($LASTEXITCODE -ne 0) {
    Write-Host "ERROR: Failed to activate virtual environment!" -ForegroundColor Red
    Write-Host ""
    Write-Host "You may need to set execution policy:" -ForegroundColor Yellow
    Write-Host "  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser"
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

# Run the application
Write-Host ""
Write-Host "Launching AI Image Upscaler..." -ForegroundColor Green
Write-Host ""

python app.py

# Inform user
Write-Host ""
Write-Host "Application closed." -ForegroundColor Cyan
Write-Host ""

Read-Host "Press Enter to exit"
