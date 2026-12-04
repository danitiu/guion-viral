# Instala las herramientas de analisis de video del plugin guion-viral (Windows).
# Uso: powershell -ExecutionPolicy Bypass -File .\instalar-analisis.ps1
$ErrorActionPreference = "Stop"
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$claude = Join-Path $env:USERPROFILE ".claude"

Write-Host "Instalando Python, ffmpeg y yt-dlp con winget ..."
foreach ($id in "Python.Python.3.12", "Gyan.FFmpeg", "yt-dlp.yt-dlp") {
    winget install --id $id -e --silent --scope user --accept-source-agreements --accept-package-agreements --disable-interactivity
}
$py = Join-Path $env:LOCALAPPDATA "Programs\Python\Python312\python.exe"
if (-not (Test-Path $py)) { $py = (Get-Command python -ErrorAction Stop).Source }
$venv = Join-Path $claude "tools\video-analisis"
Write-Host "Creando el entorno de Python en $venv ..."
& $py -m venv $venv
$vpy = Join-Path $venv "Scripts\python.exe"
& $vpy -m pip install --upgrade pip
& $vpy -m pip install -r (Join-Path $aqui "requirements.txt")
Write-Host "Listo: herramientas de analisis instaladas en $venv"
