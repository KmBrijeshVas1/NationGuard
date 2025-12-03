@echo off
echo ==================================================
echo   NationGuard NLP - One-Click Installer
echo ==================================================
echo.
echo This will download and install a portable Python environment.
echo Please wait...
echo.

powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0install_python.ps1"

echo.
echo If you see "INSTALLATION COMPLETE" above, you are ready.
echo.
pause
