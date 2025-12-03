# NationGuard NLP - Portable Python Installer
$ErrorActionPreference = "Stop"

$pythonVersion = "3.11.9"
$pythonUrl = "https://www.python.org/ftp/python/$pythonVersion/python-$pythonVersion-embed-amd64.zip"
$installDir = "$PSScriptRoot\python_dist"
$zipFile = "$PSScriptRoot\python.zip"
$getPipUrl = "https://bootstrap.pypa.io/get-pip.py"
$getPipFile = "$installDir\get-pip.py"

Write-Host "==================================================" -ForegroundColor Cyan
Write-Host "   Installing Portable Python $pythonVersion" -ForegroundColor Cyan
Write-Host "=================================================="
Write-Host ""

# 1. Create Directory
if (-not (Test-Path $installDir)) {
    New-Item -ItemType Directory -Force -Path $installDir | Out-Null
}

# 2. Download Python
Write-Host "[INFO] Downloading Python..."
Invoke-WebRequest -Uri $pythonUrl -OutFile $zipFile

# 3. Extract Python
Write-Host "[INFO] Extracting..."
Expand-Archive -Path $zipFile -DestinationPath $installDir -Force
Remove-Item $zipFile

# 4. Enable site-packages (Critical for pip)
Write-Host "[INFO] Configuring environment..."
$pthFile = "$installDir\python311._pth"
$content = Get-Content $pthFile
$content = $content -replace "#import site", "import site"
Set-Content -Path $pthFile -Value $content

# 5. Install pip
Write-Host "[INFO] Downloading pip..."
Invoke-WebRequest -Uri $getPipUrl -OutFile $getPipFile

Write-Host "[INFO] Installing pip..."
& "$installDir\python.exe" "$getPipFile"

# 6. Install Requirements
Write-Host "[INFO] Installing requirements..."
& "$installDir\python.exe" -m pip install -r "$PSScriptRoot\requirements.txt" --no-warn-script-location

# 7. Save Config
Write-Host "[INFO] Saving configuration..."
$pythonPath = "$installDir\python.exe"
$pythonPath | Out-File -FilePath "$PSScriptRoot\python_path.cfg" -Encoding ascii

Write-Host ""
Write-Host "==================================================" -ForegroundColor Green
Write-Host "   INSTALLATION COMPLETE" -ForegroundColor Green
Write-Host "=================================================="
Write-Host "Python is now installed in: $installDir"
Write-Host "You can now run 'run_server.bat'."
