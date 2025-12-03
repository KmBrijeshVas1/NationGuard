@echo off
title NationGuard NLP - Setup
color 0E

echo ==================================================
echo   NationGuard NLP - Environment Setup
echo ==================================================
echo.
echo We need to find your Python executable to run the app.
echo.

set CONFIG_FILE=python_path.cfg

REM 1. Check if config already exists
if exist %CONFIG_FILE% (
    set /p PYTHON_CMD=<%CONFIG_FILE%
    echo [INFO] Found saved configuration: %PYTHON_CMD%
    goto :VERIFY
)

REM 2. Try auto-detection
echo [INFO] Searching for Python...
where python >nul 2>nul
if %errorlevel% equ 0 (
    set PYTHON_CMD=python
    goto :SAVE
)

where py >nul 2>nul
if %errorlevel% equ 0 (
    set PYTHON_CMD=py
    goto :SAVE
)

REM 3. Manual Input or Auto-Install
echo.
echo [ERROR] Could not find a valid Python installation.
echo.
echo We can download and install a portable Python version for you.
echo This will be kept inside this folder and won't affect your system.
echo.
choice /C YN /M "Do you want to install Python automatically?"

if %errorlevel% equ 1 (
    echo.
    echo [INFO] Launching installer...
    powershell -ExecutionPolicy Bypass -File install_python.ps1
    goto :VERIFY
)

echo.
echo Please find your 'python.exe' file manually.
set /p PYTHON_CMD="Paste path to python.exe: "

REM Remove quotes if present
set PYTHON_CMD=%PYTHON_CMD:"=%

:SAVE
echo %PYTHON_CMD% > %CONFIG_FILE%
echo [INFO] Configuration saved to %CONFIG_FILE%

:VERIFY
echo.
echo [INFO] Verifying Python...
if exist %CONFIG_FILE% (
    set /p PYTHON_CMD=<%CONFIG_FILE%
)
"%PYTHON_CMD%" --version
if %errorlevel% neq 0 (
    echo [ERROR] The path seems invalid. Please try running setup_env.bat again.
    del %CONFIG_FILE%
    pause
    exit /b
)

echo.
echo [SUCCESS] Python is ready!
echo You can now run 'run_server.bat' or 'build_exe.bat'.
pause
