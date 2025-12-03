@echo off
echo ==================================================
echo   Force Restart - NationGuard NLP
echo ==================================================
echo.
echo [INFO] Killing any existing Python processes...
taskkill /F /IM python.exe >nul 2>&1
timeout /t 2 >nul

echo [INFO] Starting fresh server...
echo.
if exist "%~dp0python_dist\python.exe" (
    "%~dp0python_dist\python.exe" run.py
) else (
    python run.py
)
pause
