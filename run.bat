@echo off
REM AI Image Upscaler - Quick Launch Script
REM ========================================

echo.
echo =====================================
echo   AI Image Upscaler - Starting...
echo =====================================
echo.

REM Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found!
    echo.
    echo Please run setup first:
    echo   1. python -m venv venv
    echo   2. venv\Scripts\activate.bat
    echo   3. pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if activation was successful
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment!
    pause
    exit /b 1
)

REM Run the application
echo.
echo Launching AI Image Upscaler...
echo.
python app.py

REM Deactivate on exit
call deactivate

echo.
echo Application closed.
echo.
pause
