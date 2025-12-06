@echo off
echo WiFi Password Cracker - Administrator Mode
echo ==========================================

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

:: Check if script exists
if not exist "wifi_cracker.py" (
    echo Error: wifi_cracker.py not found
    pause
    exit /b 1
)

:: Request admin privileges
echo Requesting administrator privileges...
powershell -Command "Start-Process cmd -ArgumentList '/c python wifi_cracker.py' -Verb RunAs"

pause