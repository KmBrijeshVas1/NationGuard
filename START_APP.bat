@echo off
echo ==================================================
echo   Starting NationGuard NLP
echo ==================================================
echo.

REM 1. Look for Portable Python first (most reliable)
if exist "%~dp0python_dist\python.exe" (
    echo [INFO] Found Portable Python.
    "%~dp0python_dist\python.exe" run.py
    goto :END
)

REM 2. Look for Config
if exist python_path.cfg (
    set /p PYTHON_CMD=<python_path.cfg
    echo [INFO] Found config: %PYTHON_CMD%
    "%PYTHON_CMD%" run.py
    goto :END
)

REM 3. Fallback to system python
echo [INFO] Portable Python not found. Trying system Python...
python run.py

:END
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] App closed unexpectedly.
    echo If you haven't run ONE_CLICK_INSTALL.bat yet, please do so.
)
pause
