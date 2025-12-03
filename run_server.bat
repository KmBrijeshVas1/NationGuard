@echo off
title NationGuard NLP Server
color 0A

echo ==================================================
echo   Starting NationGuard NLP System
echo ==================================================
echo.

REM Try to find Python from config
if exist python_path.cfg (
    set /p PYTHON_CMD=<python_path.cfg
) else (
    echo [INFO] No config found. Running setup...
    call setup_env.bat
    if exist python_path.cfg (
        set /p PYTHON_CMD=<python_path.cfg
    ) else (
        exit /b
    )
)

echo [INFO] Using Python: "%PYTHON_CMD%"
echo [INFO] Launching Server...
echo [INFO] Open your browser to: http://127.0.0.1:5000/
echo.

"%PYTHON_CMD%" run.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Server crashed or failed to start.
    pause
)

pause
