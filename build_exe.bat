@echo off
title NationGuard NLP Builder
color 0B

echo ==================================================
echo   Building NationGuard NLP Executable (.exe)
echo ==================================================
echo.
echo This script will use PyInstaller to create a standalone app.
echo Ensure you have installed requirements: pip install -r requirements.txt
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

echo [INFO] Checking for PyInstaller...
"%PYTHON_CMD%" -m PyInstaller --version >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] PyInstaller not found!
    echo Installing PyInstaller...
    "%PYTHON_CMD%" -m pip install pyinstaller
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to install PyInstaller.
        pause
        exit /b
    )
)

echo [INFO] Cleaning previous builds...
rmdir /s /q build dist 2>nul

echo [INFO] Starting Build Process...
"%PYTHON_CMD%" -m PyInstaller NationGuardNLP.spec

if %errorlevel% equ 0 (
    echo.
    echo ==================================================
    echo   BUILD SUCCESSFUL!
    echo ==================================================
    echo.
    echo You can now find the app in: dist\NationGuardNLP\NationGuardNLP.exe
    echo.
    echo You can create a shortcut to that file on your desktop.
) else (
    echo.
    echo [ERROR] Build Failed. Check the error messages above.
)

pause
