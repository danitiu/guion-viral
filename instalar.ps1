# Instalador de guion-viral para Claude Code (Windows).
#
# Instala TODO en un solo paso:
#   - las skills creador-guion y verificador-datos en ~/.claude/skills
#   - los comandos /guion-* en ~/.claude/commands
#   - las herramientas del estudio de mercado: Python, ffmpeg, yt-dlp y librerias
#
# Uso desde internet (PowerShell):
#   irm https://raw.githubusercontent.com/danitiu/guion-viral/main/instalar.ps1 | iex
# Uso desde una copia descargada:
#   powershell -ExecutionPolicy Bypass -File .\instalar.ps1
#
# Opciones por variable de entorno:
#   $env:GUION_SIN_ANALISIS = "1"   -> solo skills y comandos, sin herramientas de video
#   $env:GUION_DESTINO = "C:\ruta"  -> otra carpeta .claude (para pruebas)

$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

$repoZip = "https://github.com/danitiu/guion-viral/archive/refs/heads/main.zip"
$claude = if ($env:GUION_DESTINO) { $env:GUION_DESTINO } else { Join-Path $env:USERPROFILE ".claude" }
$conAnalisis = -not $env:GUION_SIN_ANALISIS

function Write-Paso($texto) { Write-Host ""; Write-Host "==> $texto" -ForegroundColor Cyan }

# 1. Conseguir los archivos (copia local o descarga de GitHub)
$origen = $null
if ($PSScriptRoot -and (Test-Path (Join-Path $PSScriptRoot "skills\creador-guion\SKILL.md"))) {
    $origen = $PSScriptRoot
} else {
    Write-Paso "Descargando guion-viral desde GitHub"
    $tmp = Join-Path $env:TEMP ("guion-viral-" + [guid]::NewGuid().ToString("N"))
    New-Item -ItemType Directory -Force $tmp | Out-Null
    $zip = Join-Path $tmp "guion-viral.zip"
    Invoke-WebRequest -Uri $repoZip -OutFile $zip -UseBasicParsing
    Expand-Archive -Path $zip -DestinationPath $tmp -Force
    $origen = (Get-ChildItem $tmp -Directory | Where-Object { $_.Name -like "guion-viral*" } | Select-Object -First 1).FullName
}

# 2. Skills (con respaldo si ya existian)
Write-Paso "Instalando skills en $claude\skills"
$skills = Join-Path $claude "skills"
New-Item -ItemType Directory -Force $skills | Out-Null
$sello = Get-Date -Format "yyyyMMdd-HHmmss"
foreach ($s in "creador-guion", "verificador-datos") {
    $dest = Join-Path $skills $s
    if (Test-Path $dest) {
        $resp = Join-Path $claude ("respaldos\$s-$sello")
        New-Item -ItemType Directory -Force (Split-Path $resp) | Out-Null
        Move-Item $dest $resp
        Write-Host "  Ya existia $s. Respaldo en: $resp"
    }
    Copy-Item (Join-Path $origen "skills\$s") $skills -Recurse -Force
    Write-Host "  OK: $s"
}

# 3. Comandos
Write-Paso "Instalando comandos en $claude\commands"
$cmds = Join-Path $claude "commands"
New-Item -ItemType Directory -Force $cmds | Out-Null
Copy-Item (Join-Path $origen "commands\*.md") $cmds -Force
Write-Host ("  OK: " + ((Get-ChildItem (Join-Path $origen "commands\*.md")).BaseName -join ", "))

# 4. Herramientas del estudio de mercado
if ($conAnalisis) {
    Write-Paso "Instalando Python, ffmpeg y yt-dlp"
    $winget = Get-Command winget -ErrorAction SilentlyContinue
    $faltan = @()
    if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) { $faltan += "Gyan.FFmpeg" }
    if (-not (Get-Command yt-dlp -ErrorAction SilentlyContinue)) { $faltan += "yt-dlp.yt-dlp" }
    $py = Join-Path $env:LOCALAPPDATA "Programs\Python\Python312\python.exe"
    if (-not (Test-Path $py)) { $faltan += "Python.Python.3.12" }
    if ($faltan.Count -gt 0) {
        if (-not $winget) { throw "No encuentro winget. Instala a mano: Python 3.12, ffmpeg y yt-dlp, y vuelve a ejecutar este instalador." }
        foreach ($id in $faltan) {
            Write-Host "  Instalando $id ..."
            winget install --id $id -e --silent --scope user --accept-source-agreements --accept-package-agreements --disable-interactivity | Out-Null
        }
        $env:Path = [Environment]::GetEnvironmentVariable("Path", "User") + ";" + [Environment]::GetEnvironmentVariable("Path", "Machine")
    } else {
        Write-Host "  Ya estaban instalados."
    }
    if (-not (Test-Path $py)) { $py = (Get-Command python -ErrorAction Stop).Source }

    Write-Paso "Creando el entorno de analisis de video (puede tardar unos minutos)"
    $venv = Join-Path $claude "tools\video-analisis"
    if (-not (Test-Path (Join-Path $venv "Scripts\python.exe"))) { & $py -m venv $venv }
    $vpy = Join-Path $venv "Scripts\python.exe"
    & $vpy -m pip install --upgrade pip --quiet
    & $vpy -m pip install -r (Join-Path $origen "scripts\requirements.txt") --quiet
    & $vpy -c "import faster_whisper, scenedetect, cv2, librosa, shazamio; print('  OK: librerias de analisis')"
}

Write-Host ""
Write-Host "Listo. guion-viral quedo instalado." -ForegroundColor Green
Write-Host "Abre una sesion NUEVA de Claude Code y escribe:  /guion-configurar"
